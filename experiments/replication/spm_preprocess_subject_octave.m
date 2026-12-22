function spm_preprocess_subject_octave(work_root, spm_dir, subject)
% Outcome-blind SPM12 preprocessing reconstruction for one ds005684 subject.
% Settings are taken from the pinned upstream job_preprocess_ColSim_verXXXX.m.
% This script intentionally does not read the missing regressors.xlsm workbook.

if nargin < 2 || nargin > 3
    error('Usage: spm_preprocess_subject_octave(work_root, spm_dir, subject)');
end
if nargin < 3 || isempty(subject), subject = '01'; end
subject = char(subject);
if numel(subject) ~= 2 || any(subject < '0' | subject > '9')
    error('subject must be a two-digit BIDS label, e.g. 01 or 07');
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

% Read the exact BIDS SliceTiming arrays preserved in the input manifest.
% Multiband-3 has 15 distinct acquisition times shared by groups of 3 slices.
% SPM's slice-timing module supports per-slice times in milliseconds; it does
% NOT accept the repeated 15-rank pattern as a 45-slice index permutation.
manifest_file = fullfile(work_root, 'input-manifest.json');
if ~exist(manifest_file, 'file')
    error('Missing input manifest with validated BIDS SliceTiming values.');
end
manifest = jsondecode(fileread(manifest_file));
if numel(manifest.runs) ~= n_runs
    error('Expected timing metadata for all four runs.');
end
% Keep each session's measured BIDS timing independently. The four
% sessions share the same multiband rank order but not identical timing values.
% The deposited source config sets referenceSlice=1. In BIDS time-vector mode,
% preserve that intent by referencing the actual acquisition time of slice 1.
% Do not substitute the median slice time or transfer run-1 timing to other runs.
run_slice_orders = cell(1, n_runs);
run_reference_times = zeros(1, n_runs);
for rr = 1:n_runs
    candidate = double(manifest.runs(rr).slice_timing.slice_timing_ms(:))';
    if numel(candidate) ~= n_slices
        error('Run %d: expected 45 per-slice acquisition times in milliseconds.', rr);
    end
    unique_times_ms = unique(candidate);
    if numel(unique_times_ms) ~= 15
        error('Run %d: expected 15 unique acquisition times for multiband factor 3.', rr);
    end
    counts = arrayfun(@(x) sum(abs(candidate - x) < 1e-8), unique_times_ms);
    if any(counts ~= 3)
        error('Run %d: expected exactly three slices at every multiband time.', rr);
    end
    if any(candidate < 0 | candidate >= tr * 1000)
        error('Run %d: BIDS slice acquisition times must lie within [0, TR) in ms.', rr);
    end
    if ~isfield(manifest.runs(rr).slice_timing, 'spm_reference_slice_index') || ...
            double(manifest.runs(rr).slice_timing.spm_reference_slice_index) ~= 1
        error('Run %d: manifest must identify source reference slice 1.', rr);
    end
    reference_time_ms = double(manifest.runs(rr).slice_timing.spm_reference_time_ms);
    if abs(reference_time_ms - candidate(1)) > 1e-8
        error('Run %d: reference time must equal BIDS SliceTiming for slice 1.', rr);
    end
    run_slice_orders{rr} = candidate;
    run_reference_times(rr) = reference_time_ms;
end
% TA is used by SPM's batch wrapper to reconstruct TR; in time-vector mode,
% the per-slice timing values above determine the actual shifts.
ta = tr - (tr / n_slices);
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

% 2. Slice-timing correction using BIDS per-slice acquisition times (ms).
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
    matlabbatch{r}.spm.temporal.st.so = run_slice_orders{r}; % this run's 45 BIDS slice times in ms
    matlabbatch{r}.spm.temporal.st.refslice = run_reference_times(r); % this run's reference time in ms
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

fprintf('SPM preprocessing completed for sub-%s.\n', subject);
diary off;
end
