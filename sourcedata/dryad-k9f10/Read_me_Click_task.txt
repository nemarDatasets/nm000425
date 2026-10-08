
Utrecht NeuroProthese, Utrecht, 2016

**************************
Prof. Nick Ramsey
Neuroprothese@umcutrecht.nl
**********************


__Click Task - Time domain____________________________________________________________________

GENERAL INFO:

CH1 = motor strip, channel e2e3
CH2 = dlPFC strip, channel e9e11

Sampling frequency = 200Hz

______________________________________________________________________________________________________


Load *.mat file in MATLAB as:

d = load('UNP-Click_Task.mat');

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
               trl: [1x1 struct]
          Log_Rows: [45520x1 uint16]
    ClickGenerator: [45520x1 double]
       Log_Columns: [45520x1 uint16]
        parameters: [1x1 struct]          %original parameters from the *.dat file
              data: [1x1 struct]
              

>> task_info = d.task

             dat_name: 'UNP001_MoleTask_Motor-Time_GB_20160301S001R04.dat'
            threshold: 0.9000
        active_period: 0.8000
     smoothing_filter: {[6]  'equally weighted'}
    zscore_adaptation: {[30]  'stationary window'  'distraction/movement'}
              control: {'beta: 10-30Hz; weight = -1'  'gamma: 50-90Hz; weight = 1'}
            scan_rate: 3
    refractory_period: 4

    
    

In DATA_INFO you find:
 - information about the electrode strip and the task conditions and respective names/labels 
 - continuous raw signal is saved under data_info.data.motor/wm; the signal is [channels x time]
 - epoched data in trials can be found under data_info.trialdata, and the respective time indices are under data_info.time_trialdata;
 
 
TRIGGERS:
 - in the game matrix: numRow = parameters.HoleRows.NumericValue +1 = 5; numCol = parameters.HoleColumns.NumericValue +1 = 6;
 - Mole matrix is as follow:
 
  | 0  1  2  3  4  5
 -|------------------
 0| 0  1  2  3  4  5
 1| 6  7  8  9  10 11
 2| 12 13 14 15 16 17
 3| 18 19 20 21 22 23 
 4| 24 25 26 27 28 29
  

Current block:
current_block = (double(output.Log_Rows{run}).*numCol) + double(output.Log_Columns{run});

Current target (mole):
current_mole = data.trl.currentMole;
OR
current_mole = dat_infoa.trl.trl; where col1 = begsample, col2= endsample, col3=offset, col4=trigger value
 

 