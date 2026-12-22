clear
tic;
VerName = 'XXXX';
subjects = {  '01','02','03','04', '05', '06', '07', '08', '09', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30', '31', '32', '33', '34', '35'};

%%
eval(['set_general_info_ColSim']);

%%
Nsbj = length(subjects);
%Nday = length(dayDirs);
Nrun = length(runDirs);


disp('========================');
disp(['preprocessing ' sprintf('%d',Nsbj) ' subjects']);
disp('========================');

for SBJ=1:Nsbj
    disp(['Subject: ' subjects{SBJ}]);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % realign
    disp('realign...');
    matlabbatch = [];

    currentPrefix = '';
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.quality = 0.9;
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.sep = 4;
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.fwhm = 5;
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.rtm = 1;
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.interp = 2;
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.wrap = [0 0 0];
    matlabbatch{1}.spm.spatial.realign.estwrite.eoptions.weight = '';
    matlabbatch{1}.spm.spatial.realign.estwrite.roptions.which = [2 1];
    matlabbatch{1}.spm.spatial.realign.estwrite.roptions.interp = 4;
    matlabbatch{1}.spm.spatial.realign.estwrite.roptions.wrap = [0 0 0];
    matlabbatch{1}.spm.spatial.realign.estwrite.roptions.mask = 1;
    matlabbatch{1}.spm.spatial.realign.estwrite.roptions.prefix = realignDone;
    for RUN=1:Nrun
        currentDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{RUN});

        for DATA=1:Ndata-Ndiscard
            matlabbatch{1}.spm.spatial.realign.estwrite.data{RUN}{DATA} = fullfile(currentDir, [currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1']);
        end
        matlabbatch{1}.spm.spatial.realign.estwrite.data{RUN} = matlabbatch{1}.spm.spatial.realign.estwrite.data{RUN}';
    end

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % slice timing correction
    disp('slice timing correction...');
    matlabbatch = [];
    currentPrefix = realignDone;

    for RUN=1:Nrun
        currentDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{RUN});

        matlabbatch{RUN}.spm.temporal.st.nslices = Nslice;
        matlabbatch{RUN}.spm.temporal.st.tr = TR;
        matlabbatch{RUN}.spm.temporal.st.ta = TA;
        matlabbatch{RUN}.spm.temporal.st.so = sliceOrder;
        matlabbatch{RUN}.spm.temporal.st.refslice = referenceSlice;
        matlabbatch{RUN}.spm.temporal.st.prefix = timingDone;

        for DATA=1:Ndata-Ndiscard
            matlabbatch{RUN}.spm.temporal.st.scans{1}{DATA} = fullfile(currentDir, [currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1']);
            %[currentDir currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1'];
        end
        matlabbatch{RUN}.spm.temporal.st.scans{1} = matlabbatch{RUN}.spm.temporal.st.scans{1}';
    end
    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);
    close all;


    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % coregistration EPI to 3D (only estimate header info, no reslice)
    disp('coregistration EPI to 3D...');
    matlabbatch = [];
    T1file = dir ( fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir, [anatFile, '.', dataType]) );

    matlabbatch{1}.spm.spatial.coreg.estimate.ref = {fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{1},['mean'  repmat('0',1,Nstr_tr-length(num2str(Ndiscard+1))) sprintf('%d',Ndiscard+1) '.' dataType ',1'])};
    % xxx matlabbatch{1}.spm.spatial.coreg.estimate.source = {[projectDir dataDir subjects{SBJ} anatDir T1file.name ',1']};
    matlabbatch{1}.spm.spatial.coreg.estimate.source = {fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir, [T1file.name,',1'])};
    matlabbatch{1}.spm.spatial.coreg.estimate.other = {''};
    matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.cost_fun = 'nmi';
    matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.sep = [4 2];
    matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.tol = [0.02 0.02 0.02 0.001 0.001 0.001 0.01 0.01 0.01 0.001 0.001 0.001];
    matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.fwhm = [7 7];

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % segumntation of 3D
    disp('segmentation of 3D...');
    % xxx currDir = [projectDir dataDir subjects{SBJ} anatDir];
    currDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir);
    matlabbatch = [];

    matlabbatch{1}.spm.spatial.preproc.channel.vols = {fullfile(currDir, [T1file.name ',1'])};
    matlabbatch{1}.spm.spatial.preproc.channel.biasreg = 0.001;
    matlabbatch{1}.spm.spatial.preproc.channel.biasfwhm = 60;
    matlabbatch{1}.spm.spatial.preproc.channel.write = [0 1];
    matlabbatch{1}.spm.spatial.preproc.tissue(1).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',1'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(1).ngaus = 1;
    matlabbatch{1}.spm.spatial.preproc.tissue(1).native = [1 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(1).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(2).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',2'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(2).ngaus = 1;
    matlabbatch{1}.spm.spatial.preproc.tissue(2).native = [1 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(2).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(3).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',3'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(3).ngaus = 2;
    matlabbatch{1}.spm.spatial.preproc.tissue(3).native = [1 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(3).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(4).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',4'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(4).ngaus = 3;
    matlabbatch{1}.spm.spatial.preproc.tissue(4).native = [1 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(4).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(5).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',5'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(5).ngaus = 4;
    matlabbatch{1}.spm.spatial.preproc.tissue(5).native = [1 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(5).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(6).tpm = {fullfile(spmTPMDir, [spmTPMFile '.' dataType ',6'])};
    matlabbatch{1}.spm.spatial.preproc.tissue(6).ngaus = 2;
    matlabbatch{1}.spm.spatial.preproc.tissue(6).native = [0 0];
    matlabbatch{1}.spm.spatial.preproc.tissue(6).warped = [0 0];
    matlabbatch{1}.spm.spatial.preproc.warp.mrf = 1;
    matlabbatch{1}.spm.spatial.preproc.warp.cleanup = 1;
    matlabbatch{1}.spm.spatial.preproc.warp.reg = [0 0.001 0.5 0.05 0.2];
    matlabbatch{1}.spm.spatial.preproc.warp.affreg = 'mni';
    matlabbatch{1}.spm.spatial.preproc.warp.fwhm = 0;
    matlabbatch{1}.spm.spatial.preproc.warp.samp = 3;
    matlabbatch{1}.spm.spatial.preproc.warp.write = [1 1];

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % normalization 3D
    disp('normalizing 3D...');
    % xxx currDir = [projectDir dataDir subjects{SBJ} anatDir];
    currDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir);
    matlabbatch = [];

    % xxx matlabbatch{1}.spm.spatial.normalise.write.subj.def = {[currDir 'y_' T1file.name]};
    matlabbatch{1}.spm.spatial.normalise.write.subj.def = {fullfile(currDir, ['y_' T1file.name])};
    matlabbatch{1}.spm.spatial.normalise.write.subj.resample = {
        fullfile(currDir, [T1file.name ',1'])
        fullfile(currDir, ['c1' T1file.name ',1'])
        fullfile(currDir, ['c2' T1file.name ',1'])
        };
    matlabbatch{1}.spm.spatial.normalise.write.woptions.bb = [-78 -112 -70; 78 76 85];
    matlabbatch{1}.spm.spatial.normalise.write.woptions.vox = resamp_3D;
    matlabbatch{1}.spm.spatial.normalise.write.woptions.interp = 4;
    matlabbatch{1}.spm.spatial.normalise.write.woptions.prefix = normalizeDone;

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % brain mask
    disp('making brain mask...');
    % xxx currDir = [projectDir dataDir subjects{SBJ} anatDir];
    currDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir);
    matlabbatch = [];

    matlabbatch{1}.spm.util.imcalc.input = {
        fullfile(currDir, ['wc1' T1file.name ',1'])
        fullfile(currDir, ['wc2' T1file.name ',1'])
        };
    matlabbatch{1}.spm.util.imcalc.output = 'wBrainmask';
    matlabbatch{1}.spm.util.imcalc.outdir = {currDir};
    matlabbatch{1}.spm.util.imcalc.expression = '(i1+i2)>0.1';
    matlabbatch{1}.spm.util.imcalc.var = struct('name', {}, 'value', {});
    matlabbatch{1}.spm.util.imcalc.options.dmtx = 0;
    matlabbatch{1}.spm.util.imcalc.options.mask = 0;
    matlabbatch{1}.spm.util.imcalc.options.interp = 1;
    matlabbatch{1}.spm.util.imcalc.options.dtype = 4;

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % normalization EPI
    disp('normalizing EPI...');
    matlabbatch = [];
    currentPrefix = [timingDone realignDone];
    %currentPrefix = [realignDone];
    for RUN=1:Nrun
        % xxx currentDir = [projectDir dataDir subjects{SBJ} '/EPIs/' runDirs{RUN} '/'];
        currentDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{RUN});
        % xxx matlabbatch{RUN}.spm.spatial.normalise.write.subj.def = {[projectDir dataDir subjects{SBJ} anatDir 'y_'  T1file.name]};
        matlabbatch{RUN}.spm.spatial.normalise.write.subj.def = {fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir, ['y_'  T1file.name])};
        matlabbatch{RUN}.spm.spatial.normalise.write.woptions.bb = [-78 -112 -70; 78 76 85];
        matlabbatch{RUN}.spm.spatial.normalise.write.woptions.vox = resamp_epi;
        matlabbatch{RUN}.spm.spatial.normalise.write.woptions.interp = 4;
        matlabbatch{RUN}.spm.spatial.normalise.write.woptions.prefix = normalizeDone;

        for DATA=1:Ndata-Ndiscard
            % xxx matlabbatch{RUN}.spm.spatial.normalise.write.subj.resample{DATA} = [currentDir currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1'];
            matlabbatch{RUN}.spm.spatial.normalise.write.subj.resample{DATA} = fullfile(currentDir, [currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1']);

        end
        matlabbatch{RUN}.spm.spatial.normalise.write.subj.resample = matlabbatch{RUN}.spm.spatial.normalise.write.subj.resample';
    end

    % xxx currentDir = [projectDir dataDir subjects{SBJ} '/EPIs/' runDirs{1} '/'];
    currentDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{1});
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.subj.def = {fullfile(d.proj, dataDir, VerName, subjects{SBJ}, anatDir, ['y_'  T1file.name])};
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.woptions.bb = [-78 -112 -70; 78 76 85];
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.woptions.vox = resamp_epi;
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.woptions.interp = 4;
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.woptions.prefix = normalizeDone;
    matlabbatch{Nrun+1}.spm.spatial.normalise.write.subj.resample{1} = fullfile(currentDir, ['mean' repmat('0',1,Nstr_tr-length(num2str(Ndiscard+1))) sprintf('%d',Ndiscard+1) '.' dataType ',1']);

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

    %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
    % smooth EPI
    disp('smoothing...');
    matlabbatch = [];
    currentPrefix = [normalizeDone timingDone realignDone];
    %currentPrefix = [normalizeDone realignDone];
    for RUN=1:Nrun
        % xxx currentDir = [projectDir dataDir subjects{SBJ} '/EPIs/' runDirs{RUN} '/'];
        currentDir = fullfile(d.proj, dataDir, VerName, subjects{SBJ}, EPIDir, runDirs{RUN});

        matlabbatch{RUN}.spm.spatial.smooth.fwhm = fwhm_smooth;
        matlabbatch{RUN}.spm.spatial.smooth.dtype = 0;
        matlabbatch{RUN}.spm.spatial.smooth.im = 0;
        matlabbatch{RUN}.spm.spatial.smooth.prefix = smoothDone;

        for DATA=1:Ndata-Ndiscard
            matlabbatch{RUN}.spm.spatial.smooth.data{DATA} = fullfile(currentDir, [currentPrefix repmat('0',1,Nstr_tr-length(num2str(Ndiscard+DATA))) sprintf('%d',Ndiscard+DATA) '.' dataType ',1']);
        end
        matlabbatch{RUN}.spm.spatial.smooth.data = matlabbatch{RUN}.spm.spatial.smooth.data';
    end

    job_id = cfg_util('initjob',matlabbatch);
    cfg_util('run',job_id);
    cfg_util('deljob',job_id);

end
%runtime = toc;
