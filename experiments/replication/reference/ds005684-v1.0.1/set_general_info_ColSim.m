%%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% edit followings if necessary
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

%%
%%%%%%%%%%%%%%%%%%%%%%%%%
% directory info
PC_name = getenv('username'); % win
if isempty(PC_name)
    PC_name = getenv('USER'); % mac
end

if strcmp(PC_name, 'XXXXXX') 
    disp('XXX's win desktop PC')
    d.root = fullfile('XXXXXX');
    d.proj = fullfile('XXXXXX');
    d.rawdata = fullfile(d.proj, 'RawData');
    d.spm = 'XXXXXX';
elseif strcmp(PC_name, 'XXXXXX')
    disp('XXX's win laptop PC')
    d.root = fullfile('XXXXXX');
    d.proj = fullfile('XXXXXX');
    d.rawdata = fullfile(d.proj, 'RawData');
    d.spm = 'XXXXXX';
else
    error('Your PC was registered for this analysis')
end

%%%%%%%%%%%%%%%%%%%%%%%%%
% info for subjects, days, runs
runDirs = {'1','2','3','4'};
SubList4Ana = subjects;
%%%%%%%%%%%%%%%%%%%%%%%%%
% info for behavioral experiment
Ntrial = 82; % # of trials in each run
Ndata = 862; % () Number of EPI volumes for each run
Nday = 1; 
Nrun = 4;

%%%%%%%%%%%%%%%%%%%%%%%%%
% info for preprocessing
TR = 1; % time of repetition [sec]
Nslice = 45;
TA = TR - (TR/Nslice);
Ndiscard = 30; % # of itinial EPI volumes not used for analyses
 % # of slices for each volume
%sliceOrder = [1:2:33 2:2:32]; % order of EPI slices
%sliceOrder =[0	0.5225	0.065	0.5875	0.13	0.6525	0.195	0.72	0.2625	0.785	0.3275	0.85	0.3925	0.915	0.4575	0	0.5225	0.065	0.5875	0.13	0.6525	0.195	0.72	0.2625	0.785	0.3275	0.85	0.3925	0.915	0.4575	0	0.5225	0.065	0.5875	0.13	0.6525	0.195	0.72	0.2625	0.785	0.3275	0.85	0.3925	0.915	0.4575];
sliceOrder = [1	9	2	10	3	11	4	12	5	13	6	14	7	15	8	1	9	2	10	3	11	4	12	5	13	6	14	7	15	8	1	9	2	10	3	11	4	12	5	13	6	14	7	15	8];

% reference slice for slice-timing correction
% a middle slice is typically used
referenceSlice = 1;
resamp_epi = [2 2 2]; % voxel size for resampling EPI images
resamp_3D = [1 1 1]; % voxel size for resampling 3D images
fwhm_smooth = [4 4 4]; % for smoothing

%%%%%%%%%%%%%%%%%%%%%%%%%
% info for GLM

% Colors
% 1:ff0000, 2:ffaa00, 3:aaff00, 4:00ff00, 5:00ffa9, 6:00a9ff,
% 7:0000ff, 8:aa00ff, 9:ff00aa

for i = 1 : 9; CondColors{i}=['s_Color', num2str(i)]; end
for i = 1 : 9; CondRemind{i}=['s_Reminder', num2str(i)]; end
for i = 1 : 9; CondColors_R{i}=['s_Color', num2str(i),'_R']; end
for i = 1 : 9; CondColors_NR{i}=['s_Color', num2str(i),'_NR']; end
conditions_temp = horzcat(CondColors, {'s_Judge', 'r_Slected'},CondRemind);
EvalPref = {'R', 'NR'};
for i = 1 : size(EvalPref, 2)
    for j = 1 : size(conditions_temp, 2)
        conditions{(i-1)*size(conditions_temp, 2) + j} = [EvalPref{i}, '_', conditions_temp{j}];
    end
end

% name of each contrast
% at least 2 of 5 events above should be selected

% coefficient for events
% first one represents (Normal + Reverse)/2 - ITI
% so coefficients for 5 events become [0.5 0.5 0 -1 0]

data = readcell(fullfile(d.proj, 'Scripts', VerName, 'regressors.xlsm'), 'Sheet', 'reg 20220126', 'Range', [3 3 75 42]);
contrasts_name = readcell(fullfile(d.proj, 'Scripts', VerName, 'regressors.xlsm'), 'Sheet', 'reg 20220126', 'Range', [3 2 75 2])';
for i = 1:size(data,1)
    contrasts_vector{1, i} = cell2mat(data(i, :));
end
tst = tak;

Nnuisance = 6;

%%%%%%%%%%%%%%%%%%%%%%%%%
% misc
Nstr_tr = 4;

%%%%%%%%%%%%%%%%%%%%%%%%%
% directory info
exportDir = 'Export';
figDir = 'Figures';
dataDir = 'Data';
EPIDir = 'EPIs';
groupDir = 'Group';
anatDir = '3D';
condDir = 'Cond';
glmDir = 'GLM';
smoothDir = 'smoothed';
nosmoothDir = 'nosmooth';
roiDir = 'ROI';
analysisDir = 'all_trials';
groupglmDir = 'GroupAnalysis';

%%%%%%%%%%%%%%%%%%%%%%%%%
% file info
realignDone = 'r'; % prefix for realigned data
timingDone = 'a'; % prefix for slice-timing-corrected data
normalizeDone = 'w'; % prefix for normalized data
smoothDone = 's'; % prefix for smoothed data
mcFile = 'rp_'; % prefix for files that contain head-motion data
mcPostfix = [repmat('0',1,Nstr_tr-length(num2str(Ndiscard+1))) sprintf('%d',Ndiscard+1)];
anatFile = '3D_T1*'; % name of original 3D anatomical file
dataType = 'nii'; % specify data type for SPM analysis
behavFile = 'Behavior.mat'; % original behavior file
% condition file that includes onsetns and duration of each event
% this file is made by job_make_cond based on behavFile
condFile = 'Cond.mat';
smoothedData = 'swar'; % prefix for preprocessed EPI data with smoothing
nosmoothData = 'war'; % prefix for preprocessed EPI data without smoothing
smoothData_withoutSC = 'swr'; % prefix for preprocessed EPI data with smoothing (slice-timing correction was not used)
nosmoothData_withoutSC = 'wr'; % prefix for preprocessed EPI data without smoothing (slice-timing correction was not used)
%%%%%%%%%%%%%%%%%%%%%%%%%
% SPM info
% directory that contains templete file used for segmentation
% spmDir is a global variable stated in addpath_analysis.m
spmTPMDir = [d.spm '/tpm/'];
spmTPMFile = 'TPM'; % templete file
units = 'scans';
