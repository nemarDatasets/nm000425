[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000425-blue)](https://doi.org/10.82901/nemar.nm000425)

# Data from: Fully implanted brain-computer interface in a locked-in patient with ALS

## What this dataset is

BIDS (raw) iEEG dataset: Data from: Fully implanted brain-computer interface in a locked-in patient with ALS. This deposit contains 1 participant(s); 2 iEEG recording(s); task(s): click, cursor. Source record: https://datadryad.org/dataset/doi:10.5061/dryad.k9f10.
Two brain-computer interface runs from the Utrecht NeuroProsthesis (UNP) patient with late-stage amyotrophic lateral
sclerosis: subdural electrode strips over the hand motor cortex and the dorsolateral prefrontal cortex connected to a
fully implanted transmitter (article: ClinicalTrials.gov NCT02224469). The patient controlled a cursor (target task) and
generated "brain clicks" (click task) by attempting hand movements.


## Citation and contact

Mariska J. Vansteensel, Elmar G. M. Pels, Martin G. Bleichner, Mariana P. Branco, Timothy Denison, Zachary V. Freudenburg, Peter Gosselaar, Sacha Leinders, Thomas H. Ottens, Max A. Van Den Boom, Peter C. Van Rijen, Erik J. Aarnoutse, Nick F. Ramsey. "Fully implanted brain-computer interface in a locked-in patient with ALS". https://datadryad.org/dataset/doi:10.5061/dryad.k9f10. This deposit is a signal-identical BIDS conversion of that release.

## Source
- Dryad: Mariska J. Vansteensel, Elmar G. M. Pels, Martin G. Bleichner, Mariana P. Branco, Timothy Denison, Zachary V. Freudenburg, Peter Gosselaar, Sacha Leinders, Thomas H. Ottens, Max A. Van Den Boom, Peter C. Van Rijen, Erik J. Aarnoutse, Nick F. Ramsey. Data from: Fully implanted brain-computer interface in a locked-in patient with ALS.
  doi:10.5061/dryad.k9f10. License CC0 1.0.
- Article: N Engl J Med 375:2060-2066 (2016), doi:10.1056/NEJMoa1608085.
- The 4 release files were downloaded through the Dryad API and matched the Dryad md5 digests.

## Contents
- `sub-01/ieeg/sub-01_task-cursor_run-01`: target task, 304.0 s (2 channels, 200 Hz); `sub-01_task-click_run-01`: click task, 227.6 s (2 channels, 200 Hz).
- Channels: `motor_e2e3` (README CH1, motor strip contacts e2-e3) and `dlPFC_e9e11` (CH2, dlPFC strip contacts e9-e11), the
  continuous signals `data.data.motor` / `data.data.wm`, uint16 values as stored; unit nominal µV, i.e. uncalibrated A/D
  units (see Units below).
- `events.tsv`: the trigger table `data.data.trl` (begsample, endsample, offset from cue, value).
- `sourcedata/dryad-k9f10/`: the two `.mat` files (`UNP_Target_Task.mat`, `UNP_Click_Task.mat`) and both upstream README copies (`Read_me_Target_task.txt`, `Read_me_Click_task.txt`). The `.mat` files were re-saved with recording dates and BCI2000 session/file identifiers (`task.dat_name`, plus `DataDirectory`, `SubjectName`, and `StorageTime` in `UNP_Click_Task.mat`) replaced by neutral codes (`sub-01_task-cursor_run-01.dat`, `sub-01_task-click_run-01.dat`) and MAT header dates scrubbed; the matching `dat_name` lines in both README copies were updated the same way. Signal arrays, epoched copies (`trialdata`), and remaining BCI2000 parameters are preserved unchanged.

## Localisation
No coordinates are released. electrodes.tsv lists contacts e2, e3 (motor strip) and e9, e11 (dlPFC strip) with x, y, z = n/a.

## Privacy
Recording dates and BCI2000 source file/session identifiers in `sourcedata/` were replaced with neutral codes (`sub-01_task-cursor_run-01.dat`, `sub-01_task-click_run-01.dat`) and MAT header dates scrubbed. No participant names or dates finer than publication year appear in the dataset. The two upstream README copies in `sourcedata/dryad-k9f10/` (`Read_me_Target_task.txt`, `Read_me_Click_task.txt`) keep the name of one of the listed authors and the source lab's group contact address as published on Dryad.

## Study and ethics
Research data: recordings of the first (and, in the article, only implanted) participant of the Utrecht NeuroProsthesis study
(ClinicalTrials.gov NCT02224469), released by the authors on Dryad with the article Vansteensel MJ et al. (2016) N Engl J Med
375:2060-2066, doi:10.1056/NEJMoa1608085. One participant is the whole cohort of the study, which is why the dataset is small.

Verbatim from the article (Europe PMC PMC5326682, Methods, Patient):

> "The study was approved by the ethics committee at the University Medical Center Utrecht in accordance with the 2013 provisions
> of the Declaration of Helsinki. Informed consent was obtained (see the Supplementary Appendix, available with the full text of
> this article at NEJM.org). This is the first patient to be enrolled in this program."


## Nominal µV: uncalibrated A/D units
Historical note: version 1.0.0 labeled the ECoG channel units as `n/a`; since version 1.0.1, both `channels.tsv` and the BrainVision `.vhdr` headers declare `µV` without altering the underlying `.eeg` sample values.

The µV in channels.tsv and the .vhdr headers is nominal. It comes from the recording software's parameter SourceChGain = 1
('A/D units -> muV') with offset 0, not from a calibration of the implanted device: the stored values are unsigned A/D units at
a mid-scale level (click run: motor_e2e3 345-788, mean 507; dlPFC_e9e11 466-633, mean 545; cursor run: means 504 and 545),
and the two strips have separate amplifiers ("motor and dlPFC-strips have independent analog amplifiers on the device, therefore
the absolute HFB-power values of motor and dlPFC cannot be compared"; Pels et al. 2019, Clin Neurophysiol,
doi:10.1016/j.clinph.2019.07.020, Fig. 3 legend). Use the signals for relative measures within a channel (e.g. power changes
between task and rest); do not compare absolute amplitudes between the two channels or with other datasets, and remove the
DC level before analysis.

## Licence and ethics status (2026-12-02)

- Licence recorded for this deposit: CC0-1.0 (matching the open licence stated by the source record).
- Ethics approvals recorded in dataset_description.json: The study was approved by the ethics committee at the University Medical Center Utrecht in accordance with the 2013 provisions of the Declaration of Helsinki; informed consent was obtained. Source: Vansteensel et al. 2016, N Engl J Med 375:2060-2066, doi:10.1056/NEJMoa1608085 (Methods, Patient); ClinicalTrials.gov NCT02224469.

## At a glance

- 1 participant; 2 iEEG BrainVision recordings (2 channels per recording, 200 Hz); tasks: `click`, `cursor` (see Conversion below).

## Conversion

Converted to BIDS iEEG (`DatasetType`: `raw`) using `code/convert_als_bids.py` without altering the underlying signal values. Sidecar sampling frequency: 200.0 Hz.

## File Layout

- `dataset_description.json`: BIDS dataset metadata, authorship, `CC0-1.0` license, ethics approval, and pinned Dryad `SourceDatasets` provenance.
- `LICENSE`: Official Creative Commons CC0 1.0 Universal (`CC0-1.0`) legal text.
- `participants.tsv` and `participants.json`: Participant metadata for `sub-01`.
- `space-Other_electrodes.json`, `task-click_events.json`, `task-cursor_events.json`: Top-level electrode and task event dictionaries.
- `sub-01/ieeg/`: 2 continuous iEEG recordings in BrainVision format (`sub-01_task-click_run-01_ieeg.{vhdr,vmrk,eeg}`, `sub-01_task-cursor_run-01_ieeg.{vhdr,vmrk,eeg}`; 2 channels each, 200 Hz) with accompanying `*_ieeg.json`, `*_channels.tsv`, `*_events.tsv`, `*_electrodes.tsv`, and `*_coordsystem.json` sidecars.
- `sourcedata/dryad-k9f10/`: De-identified copies of the upstream Dryad `.mat` files and README files (`UNP_Click_Task.mat`, `UNP_Target_Task.mat`, `Read_me_Click_task.txt`, `Read_me_Target_task.txt`).
- `code/`: Conversion and maintenance scripts (`convert_als_bids.py`, `bids_io_helpers.py`, `bids_common.py`, `fix_nm000425_units.py`, `conversion_report.json`).
- `CHANGES`: Revision history.
