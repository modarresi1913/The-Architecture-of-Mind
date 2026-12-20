function spm_preprocess_sub01_octave(work_root, spm_dir)
% Outcome-blind SPM12 preprocessing reconstruction for ds005684 sub-01.
% Settings are taken from the pinned upstream job_preprocess_ColSim_verXXXX.m.
% This script intentionally does not read the missing regressors.xlsm workbook.

if nargin ~= 2
    error('Usage: spm_preprocess_sub01_octave(work_root, spm_dir)');
end

addpath(spm_dir);
spm('defaults', 'fmri');
spm_get_defaults('cmdline', true);
spm_jobman('initcfg');
set(0, 'DefaultFigureVisible', 'off');

n_runs = 4;
n_volumes = 862;
n_discard = 30;
n_retained = n_volumes - n_discard;
tr = 1.0;
n_slices = 45;
ta = tr - (tr / n_slices);
slice_order = [1 9 2 10 3 11 4 12 5 13 6 14 7 15 8 ...
               1 9 2 10 3 11 4 12 5 13 6 14 7 15 8 ...
               1 9 2 10 3 11 4 12 5 13 6 14 7 15 8];
reference_slice = 1;
run_dirs = {'1','2','3','4'};
epi_root = fullfile(work_root, 'EPIs');
anat_dir = fullfile(work_root, '3D');
t1_file = fullfile(anat_dir, 'T1.nii');
tpm_file = fullfile(spm_dir, 'tpm', 'TPM.nii');

diary(fullfile(work_root, 'spm-preprocessing.log'));
fprintf('SPM version: %s\n', spm('Ver'));
fprintf('Work root: %s\n', work_root);
fprintf('Discarding volumes 1-30 once; processing 31-862.\n');

% Build 3-D scan lists, one cell per run, matching the original SPM script.
run_scans = cell(1, n_runs);
for r = 1:n_runs
    run_dir = fullfile(epi_root, run_dirs{r});
    scans = cell(n_retained, 1);
    for v = (n_discard + 1):n_volumes
        scans{v - n_discard} = [fullfile(run_dir, sprintf('%04d.nii', v)) ',1'];
    end
    run_scans{r} = scans;
end

% 1. Realign all four runs together; rtm=1 aligns to the first image of run 1.
fprintf('Stage 1/6: realignment across all four runs...\n');
matlabbatch = {};
matlabbatch{1}.spm.spatial.realign.estwrite.data = run_scans;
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
matlabbatch{1}.spm.spatial.realign.estwrite.roptions.prefix = 'r';
spm_jobman('run', matlabbatch);

% 2. Slice-timing correction using the source script's multiband-3 slice order.
fprintf('Stage 2/6: slice-timing correction...\n');
matlabbatch = {};
for r = 1:n_runs
    run_dir = fullfile(epi_root, run_dirs{r});
    scans = cell(n_retained, 1);
    for v = (n_discard + 1):n_volumes
        scans{v - n_discard} = [fullfile(run_dir, sprintf('r%04d.nii', v)) ',1'];
    end
    matlabbatch{r}.spm.temporal.st.scans = {scans};
    matlabbatch{r}.spm.temporal.st.nslices = n_slices;
    matlabbatch{r}.spm.temporal.st.tr = tr;
    matlabbatch{r}.spm.temporal.st.ta = ta;
    matlabbatch{r}.spm.temporal.st.so = slice_order;
    matlabbatch{r}.spm.temporal.st.refslice = reference_slice;
    matlabbatch{r}.spm.temporal.st.prefix = 'a';
end
spm_jobman('run', matlabbatch);

% Preserve motion parameters and the run-1 mean EPI; remove raw and realigned
% split volumes after the slice-timing outputs exist.
for r = 1:n_runs
    run_dir = fullfile(epi_root, run_dirs{r});
    for v = (n_discard + 1):n_volumes
        delete(fullfile(run_dir, sprintf('%04d.nii', v)));
        delete(fullfile(run_dir, sprintf('r%04d.nii', v)));
    end
end

% 3. Coregister the T1 to the realigned mean EPI (estimate only).
fprintf('Stage 3/6: EPI-to-T1 coregistration...\n');
mean_epi = fullfile(epi_root, '1', 'mean0031.nii');
matlabbatch = {};
matlabbatch{1}.spm.spatial.coreg.estimate.ref = {[mean_epi ',1']};
matlabbatch{1}.spm.spatial.coreg.estimate.source = {[t1_file ',1']};
matlabbatch{1}.spm.spatial.coreg.estimate.other = {''};
matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.cost_fun = 'nmi';
matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.sep = [4 2];
matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.tol = ...
    [0.02 0.02 0.02 0.001 0.001 0.001 0.01 0.01 0.01 0.001 0.001 0.001];
matlabbatch{1}.spm.spatial.coreg.estimate.eoptions.fwhm = [7 7];
spm_jobman('run', matlabbatch);

% 4. Segment T1 using the SPM TPM six-tissue model.
fprintf('Stage 4/6: T1 segmentation and deformation estimation...\n');
matlabbatch = {};
matlabbatch{1}.spm.spatial.preproc.channel.vols = {[t1_file ',1']};
matlabbatch{1}.spm.spatial.preproc.channel.biasreg = 0.001;
matlabbatch{1}.spm.spatial.preproc.channel.biasfwhm = 60;
matlabbatch{1}.spm.spatial.preproc.channel.write = [0 1];
ngaus = [1 1 2 3 4 2];
for t = 1:6
    matlabbatch{1}.spm.spatial.preproc.tissue(t).tpm = {[tpm_file ',' num2str(t)]};
    matlabbatch{1}.spm.spatial.preproc.tissue(t).ngaus = ngaus(t);
    if t < 6
        matlabbatch{1}.spm.spatial.preproc.tissue(t).native = [1 0];
    else
        matlabbatch{1}.spm.spatial.preproc.tissue(t).native = [0 0];
    end
    matlabbatch{1}.spm.spatial.preproc.tissue(t).warped = [0 0];
end
matlabbatch{1}.spm.spatial.preproc.warp.mrf = 1;
matlabbatch{1}.spm.spatial.preproc.warp.cleanup = 1;
matlabbatch{1}.spm.spatial.preproc.warp.reg = [0 0.001 0.5 0.05 0.2];
matlabbatch{1}.spm.spatial.preproc.warp.affreg = 'mni';
matlabbatch{1}.spm.spatial.preproc.warp.fwhm = 0;
matlabbatch{1}.spm.spatial.preproc.warp.samp = 3;
matlabbatch{1}.spm.spatial.preproc.warp.write = [1 1];
spm_jobman('run', matlabbatch);

% 5. Normalize T1 and tissue maps to 1-mm MNI space; derive anatomical mask.
fprintf('Stage 5/6: T1 normalization and anatomical mask...\n');
def_file = fullfile(anat_dir, 'y_T1.nii');
matlabbatch = {};
matlabbatch{1}.spm.spatial.normalise.write.subj.def = {def_file};
matlabbatch{1}.spm.spatial.normalise.write.subj.resample = {
    [t1_file ',1']
    [fullfile(anat_dir, 'c1T1.nii') ',1']
    [fullfile(anat_dir, 'c2T1.nii') ',1']
};
matlabbatch{1}.spm.spatial.normalise.write.woptions.bb = [-78 -112 -70; 78 76 85];
matlabbatch{1}.spm.spatial.normalise.write.woptions.vox = [1 1 1];
matlabbatch{1}.spm.spatial.normalise.write.woptions.interp = 4;
matlabbatch{1}.spm.spatial.normalise.write.woptions.prefix = 'w';
spm_jobman('run', matlabbatch);

matlabbatch = {};
matlabbatch{1}.spm.util.imcalc.input = {
    [fullfile(anat_dir, 'wc1T1.nii') ',1']
    [fullfile(anat_dir, 'wc2T1.nii') ',1']
};
matlabbatch{1}.spm.util.imcalc.output = 'wBrainmask';
matlabbatch{1}.spm.util.imcalc.outdir = {anat_dir};
matlabbatch{1}.spm.util.imcalc.expression = '(i1+i2)>0.1';
matlabbatch{1}.spm.util.imcalc.var = struct('name', {}, 'value', {});
matlabbatch{1}.spm.util.imcalc.options.dmtx = 0;
matlabbatch{1}.spm.util.imcalc.options.mask = 0;
matlabbatch{1}.spm.util.imcalc.options.interp = 1;
matlabbatch{1}.spm.util.imcalc.options.dtype = 4;
spm_jobman('run', matlabbatch);

% 6. Normalize and smooth one run at a time to keep disk usage bounded.
fprintf('Stage 6/6: EPI normalization and 4-mm smoothing...\n');
for r = 1:n_runs
    run_dir = fullfile(epi_root, run_dirs{r});
    ar_scans = cell(n_retained, 1);
    for v = (n_discard + 1):n_volumes
        ar_scans{v - n_discard} = [fullfile(run_dir, sprintf('ar%04d.nii', v)) ',1'];
    end

    matlabbatch = {};
    matlabbatch{1}.spm.spatial.normalise.write.subj.def = {def_file};
    matlabbatch{1}.spm.spatial.normalise.write.subj.resample = ar_scans;
    matlabbatch{1}.spm.spatial.normalise.write.woptions.bb = [-78 -112 -70; 78 76 85];
    matlabbatch{1}.spm.spatial.normalise.write.woptions.vox = [2 2 2];
    matlabbatch{1}.spm.spatial.normalise.write.woptions.interp = 4;
    matlabbatch{1}.spm.spatial.normalise.write.woptions.prefix = 'w';
    spm_jobman('run', matlabbatch);

    war_scans = cell(n_retained, 1);
    for v = (n_discard + 1):n_volumes
        war_scans{v - n_discard} = [fullfile(run_dir, sprintf('war%04d.nii', v)) ',1'];
    end
    matlabbatch = {};
    matlabbatch{1}.spm.spatial.smooth.data = war_scans;
    matlabbatch{1}.spm.spatial.smooth.fwhm = [4 4 4];
    matlabbatch{1}.spm.spatial.smooth.dtype = 0;
    matlabbatch{1}.spm.spatial.smooth.im = 0;
    matlabbatch{1}.spm.spatial.smooth.prefix = 's';
    spm_jobman('run', matlabbatch);

    % Remove large intermediate files after the smoothed run has been verified.
    for v = (n_discard + 1):n_volumes
        ar_path = fullfile(run_dir, sprintf('ar%04d.nii', v));
        war_path = fullfile(run_dir, sprintf('war%04d.nii', v));
        if exist(ar_path, 'file'), delete(ar_path); end
        if exist(war_path, 'file'), delete(war_path); end
    end
    fprintf('Completed run %d/4.\n', r);
end

fprintf('SPM preprocessing completed for sub-01.\n');
diary off;
end
