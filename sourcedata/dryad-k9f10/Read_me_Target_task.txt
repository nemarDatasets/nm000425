
Utrecht NeuroProthese, Utrecht, 2016

**************************
Prof. Nick Ramsey
Neuroprothese@umcutrecht.nl
**********************


__Target Task - Time domain____________________________________________________________________

GENERAL INFO:

CH1 = motor strip, channel e2e3
CH2 = dlPFC strip, channel e9e11

Sampling frequency = 200Hz

___________________________________________________________________________________________________


Load *.mat file in MATLAB as:

d = load('UNP-Target_Task.mat');

>> d
        data: [1x1 struct]
	task: [1x1 struct]

    
>> data_info = d.data

         subj_name: 1
        rec_domain: 'time'
             strip: [1 2]
         stripname: {2x1 cell}
        conditions: 2
     conditionName: {2x1 cell}
         trialdata: {1x16 cell}
    time_trialdata: {1x16 cell}
              data: [1x1 struct]
              

>> task_info = d.task

      dat_name: 'UNP001_cursortask_motor_time_20151201S001R01.dat'
        offset: 5.2161
          gain: 0.9768
         score: 93             %accuracy 93%
        
        
        

In DATA_INFO you find:
 - information about the electrode strip and the task conditions and respective names/labels 
 - continuous raw signal is saved under data_info.data.motor/wm; the signal is [channels x time]
 - epoched data in trials can be found under data_info.trialdata, and the respective time indices are under data_info.time_trialdata;
 
 
TRIGGERS:
 - triggers = data_info.data.trl;  where col1 = begsample, col2= endsample, col3=offset from cue in samples, col4=trigger value
 - trigger value: 1-low target,  2-high target
 

 