function ir12_generate_spm_native_designs(work_root, spm_dir, output_root)
% Generate first-level designs with SPM12's own fmri_spec pipeline.
% Outcome-blind. Requires completed sub-01 preprocessing and preserved BIDS events.
% Usage: ir12_generate_spm_native_designs('work','spm12-r7771','work/spm-native-designs')

if nargin ~= 3
    error('Usage: ir12_generate_spm_native_designs(work_root, spm_dir, output_root)');
end
addpath(spm_dir);
spm('defaults','fmri');
spm_get_defaults('cmdline',true);
spm_jobman('initcfg');
set(0,'DefaultFigureVisible','off');

nrun = 4; nvol = 862; discard = 30; nscan = nvol-discard;
TR = 1.0; microtime_resolution = 16; microtime_bins = [1 8];
event_root = fullfile(work_root,'bids-events','sub-01');
epi_root = fullfile(work_root,'EPIs');
if ~exist(output_root,'dir'), mkdir(output_root); end
if ~exist(fullfile(work_root,'input-manifest.json'),'file')
    error('Missing pinned input-manifest.json');
end

for mt = microtime_bins
    for run = 1:nrun
        ses = sprintf('ses-%02d',run);
        event_file = fullfile(event_root,ses,'func',sprintf('sub-01_%s_task-color_run-%02d_events.tsv',ses,run));
        if ~exist(event_file,'file'), error('Missing events: %s',event_file); end
        [stim,evals] = read_and_pair_events(event_file);
        % BIDS event times are referenced to original volume 1. SPM scan 1 is
        % original volume 31, so shift every onset by the 30-s discarded prefix.
        [conds,cond_names] = make_conditions(stim,evals,discard*TR);

        run_dir = fullfile(epi_root,num2str(run));
        scans = cell(nscan,1);
        actual_count = 0;
        for v = discard+1:nvol
            p = fullfile(run_dir,sprintf('swar%04d.nii',v));
            if exist(p,'file'), actual_count = actual_count + 1; end
        end
        if actual_count == nscan
            scan_source = 'actual preprocessed swar volumes';
            for v = discard+1:nvol
                p = fullfile(run_dir,sprintf('swar%04d.nii',v));
                scans{v-discard} = [p ',1'];
            end
        elseif actual_count == 0
            % Design-only fallback: repeated mean-EPI header. SPM's first-level
            % design construction depends on scan count/timing, not voxel values.
            % This is explicitly marked and must never be used for model estimation.
            placeholder = fullfile(epi_root,'1','mean0031.nii');
            if ~exist(placeholder,'file')
                error('No complete swar series and no mean-EPI placeholder: %s',placeholder);
            end
            scan_source = 'design-only repeated mean-EPI placeholder; no GLM estimation permitted';
            for k=1:nscan, scans{k}=[placeholder ',1']; end
        else
            error('Run %d: partial swar series (%d/%d); refusing mixed scan list',run,actual_count,nscan);
        end
        motion_files = dir(fullfile(run_dir,'rp_*.txt'));
        if numel(motion_files) ~= 1
            error('Run %d: expected exactly one rp_*.txt; found %d',run,numel(motion_files));
        end
        motion_file = fullfile(run_dir,motion_files(1).name);
        motion = load(motion_file);
        if ~isequal(size(motion),[nscan 6]) || any(~isfinite(motion(:)))
            error('Run %d: motion matrix must be finite %d-by-6',run,nscan);
        end
        fid=fopen(motion_file,'rb'); bytes=fread(fid,Inf,'*uint8'); fclose(fid);
        motion_hash=hash('sha256',char(bytes'));

        outdir=fullfile(output_root,sprintf('run-%02d-T0-%02d',run,mt));
        if ~exist(outdir,'dir'), mkdir(outdir); end
        matlabbatch={};
        matlabbatch{1}.spm.stats.fmri_spec.dir={outdir};
        matlabbatch{1}.spm.stats.fmri_spec.timing.units='secs';
        matlabbatch{1}.spm.stats.fmri_spec.timing.RT=TR;
        matlabbatch{1}.spm.stats.fmri_spec.timing.fmri_t=microtime_resolution;
        matlabbatch{1}.spm.stats.fmri_spec.timing.fmri_t0=mt;
        matlabbatch{1}.spm.stats.fmri_spec.sess.scans=scans;
        matlabbatch{1}.spm.stats.fmri_spec.sess.cond=conds;
        matlabbatch{1}.spm.stats.fmri_spec.sess.multi={''};
        matlabbatch{1}.spm.stats.fmri_spec.sess.regress=struct('name',{},'val',{});
        matlabbatch{1}.spm.stats.fmri_spec.sess.multi_reg={motion_file};
        matlabbatch{1}.spm.stats.fmri_spec.sess.hpf=128;
        matlabbatch{1}.spm.stats.fmri_spec.fact=struct('name',{},'levels',{});
        matlabbatch{1}.spm.stats.fmri_spec.bases.hrf.derivs=[0 0];
        matlabbatch{1}.spm.stats.fmri_spec.volt=1;
        matlabbatch{1}.spm.stats.fmri_spec.global='None';
        matlabbatch{1}.spm.stats.fmri_spec.mthresh=0.8;
        matlabbatch{1}.spm.stats.fmri_spec.mask={''};
        matlabbatch{1}.spm.stats.fmri_spec.cvi='AR(1)';
        spm_jobman('run',matlabbatch);

        loaded=load(fullfile(outdir,'SPM.mat'));
        SPM=loaded.SPM;
        X=full(SPM.xX.X);
        if size(X,1) ~= nscan
            error('Run %d T0 %d: SPM raw design has %d rows, expected %d',run,mt,size(X,1),nscan);
        end
        Xfiltered=full(spm_filter(SPM.xX.K,X));
        write_matrix(fullfile(outdir,'SPM-xX-X.csv'),X);
        write_matrix(fullfile(outdir,'SPM-xX-X-highpass-filtered.csv'),Xfiltered);
        if isfield(SPM.xX,'K') && isfield(SPM.xX.K(1),'X0')
            write_matrix(fullfile(outdir,'SPM-highpass-X0.csv'),full(SPM.xX.K(1).X0));
        else
            error('SPM high-pass DCT basis unavailable in SPM.xX.K(1).X0');
        end
        write_names(fullfile(outdir,'SPM-column-names.tsv'),SPM.xX.name);
        write_names(fullfile(outdir,'SPM-condition-names.tsv'),cond_names);
        write_names(fullfile(outdir,'SPM-scan-list.txt'),scans);
        write_condition_events(fullfile(outdir,'SPM-condition-events.tsv'),conds);
        fid=fopen(fullfile(outdir,'motion-source-sha256.txt'),'w');
        fprintf(fid,'%s  %s\n',motion_hash,motion_files(1).name); fclose(fid);
        fid=fopen(fullfile(outdir,'SPM-design-metadata.txt'),'w');
        fprintf(fid,'SPM_version\t%s\n',spm('Ver'));
        fprintf(fid,'scan_source\t%s\n',scan_source);
        fprintf(fid,'event_time_origin\tBIDS original run onset; shifted to retained-volume-31 origin\n');
        fprintf(fid,'discarded_initial_volumes\t%d\ndiscarded_initial_seconds\t%.9f\n',discard,discard*TR);
        fprintf(fid,'run\t%d\nT0\t%d\nfmri_t\t%d\nTR_seconds\t%.9f\nscans\t%d\n',run,mt,microtime_resolution,TR,nscan);
        fprintf(fid,'high_pass_seconds\t128\nbasis\tcanonical HRF; derivatives [0 0]\nserial_correlation\tAR(1)\nmotion_columns\t6\nmotion_transform\tSPM spm_detrend p=0 (column mean-centering)\nmotion_sha256\t%s\n',motion_hash);
        fprintf(fid,'raw_design_rank\t%d\nraw_design_columns\t%d\nhighpass_filtered_rank\t%d\nhighpass_filtered_columns\t%d\n',rank(X),size(X,2),rank(Xfiltered),size(Xfiltered,2));
        fclose(fid);
        save(fullfile(outdir,'SPM-native-design.mat'),'SPM','-mat7-binary');
        fprintf('Exported run %d T0=%d: %d x %d raw; %d x %d high-pass-filtered.\n',run,mt,size(X,1),size(X,2),size(Xfiltered,1),size(Xfiltered,2));
    end
end
end

function [stim,evals] = read_and_pair_events(path)
fid=fopen(path,'r'); if fid<0, error('Cannot open %s',path); end
header=fgetl(fid); names=strsplit(strtrim(header),sprintf('\t'));
required={'onset','duration','timing_type','color_type','report_type'};
idx=zeros(1,numel(required));
for k=1:numel(required)
    q=find(strcmp(names,required{k}),1);
    if isempty(q), fclose(fid); error('Missing TSV column %s in %s',required{k},path); end
    idx(k)=q;
end
stim=struct('onset',{},'color',{},'report',{});
evals=struct('onset',{},'color',{},'report',{});
line_no=1;
while true
    line=fgetl(fid); if ~ischar(line), break; end
    line_no=line_no+1; if isempty(strtrim(line)), continue; end
    cells=strsplit(line,sprintf('\t'),'collapsedelimiters',false);
    if numel(cells)<max(idx), fclose(fid); error('Malformed TSV row %d',line_no); end
    onset=str2double(cells{idx(1)}); duration=str2double(cells{idx(2)});
    kind=cells{idx(3)}; color=str2double(cells{idx(4)}); report=cells{idx(5)};
    if ~isfinite(onset)||~isfinite(duration)||~isfinite(color)||duration~=0
        fclose(fid); error('Invalid event numeric field at row %d',line_no);
    end
    if color<1||color>9||~any(strcmp(report,{'Report','No_Report'}))
        fclose(fid); error('Invalid condition label at row %d',line_no);
    end
    item=struct('onset',onset,'color',color,'report',report);
    if strcmp(kind,'Stim'), stim(end+1)=item;
    elseif strcmp(kind,'Eval'), evals(end+1)=item;
    else, fclose(fid); error('Unexpected timing_type %s',kind);
    end
end
fclose(fid);
if numel(stim)~=81||numel(evals)~=81
    error('%s: expected 81 Stim and 81 Eval rows',path);
end
for k=1:81
    if stim(k).color~=evals(k).color || ~strcmp(stim(k).report,evals(k).report)
        error('%s: Stim/Eval pair %d mismatch',path,k);
    end
    jd=evals(k).onset-stim(k).onset-3.3;
    if jd<3.7||jd>5.2, error('%s: implausible rating duration %.6f',path,jd); end
end
end

function [conds,names] = make_conditions(stim,evals,discard_seconds)
conds=struct('name',{},'onset',{},'duration',{},'tmod',{},'pmod',{},'orth',{});
names={};
for event_type=1:2
    if event_type==1, source=stim; prefix='target'; else, source=evals; prefix='reminder'; end
    for report_cell={'Report','No_Report'}
        report=report_cell{1};
        for color=1:9
            label=sprintf('%s_%s_color_%d',prefix,report,color);
            onset=[]; duration=[];
            for k=1:numel(source)
                if strcmp(source(k).report,report)&&source(k).color==color
                    onset(end+1)=source(k).onset-discard_seconds; duration(end+1)=0;
                end
            end
            if isempty(onset), error('Missing events for %s',label); end
            conds(end+1)=new_condition(label,onset,duration); names{end+1}=label;
        end
    end
end
for report_cell={'Report','No_Report'}
    report=report_cell{1}; onset=[]; duration=[];
    for k=1:numel(stim)
        if strcmp(stim(k).report,report)
            onset(end+1)=stim(k).onset+1.3-discard_seconds;
            duration(end+1)=evals(k).onset-stim(k).onset-3.3;
        end
    end
    label=['rating_window_' report]; conds(end+1)=new_condition(label,onset,duration); names{end+1}=label;
end
for report_cell={'Report','No_Report'}
    report=report_cell{1}; onset=[]; duration=[];
    for k=1:numel(stim)
        if strcmp(stim(k).report,report), onset(end+1)=stim(k).onset-1.0-discard_seconds; duration(end+1)=1.0; end
    end
    label=['pre_stimulus_cue_' report]; conds(end+1)=new_condition(label,onset,duration); names{end+1}=label;
end
onset=[stim.onset]+0.3-discard_seconds; duration=ones(size(onset));
conds(end+1)=new_condition('post_color_fixation',onset,duration); names{end+1}='post_color_fixation';
conds(end+1)=new_condition('initial_reference_color_9',stim(1).onset-3.0-discard_seconds,0.3); names{end+1}='initial_reference_color_9';
end

function c = new_condition(name,onset,duration)
c=struct('name',name,'onset',onset(:)','duration',duration(:)','tmod',0,'pmod',struct('name',{},'param',{},'poly',{}),'orth',1);
end

function write_matrix(path,X)
dlmwrite(path,X,'delimiter',',','precision','%.12g');
end

function write_names(path,names)
if ischar(names), names=cellstr(names); end
fid=fopen(path,'w');
for k=1:numel(names), fprintf(fid,'%d\t%s\n',k,names{k}); end
fclose(fid);
end


function write_condition_events(path,conds)
fid=fopen(path,'w');
fprintf(fid,'condition\tonset_seconds\tduration_seconds\n');
for k=1:numel(conds)
    for j=1:numel(conds(k).onset)
        fprintf(fid,'%s\t%.9f\t%.9f\n',conds(k).name,conds(k).onset(j),conds(k).duration(j));
    end
end
fclose(fid);
end
