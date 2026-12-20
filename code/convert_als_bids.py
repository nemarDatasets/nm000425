"""d3-dryad-als-bci (Dryad doi:10.5061/dryad.k9f10; Vansteensel et al., NEJM 2016, doi:10.1056/NEJMoa1608085) -> BIDS-iEEG.
Source: UNP_Target_Task.mat, UNP_Click_Task.mat (+ Read_me txt). Per file: data.data.motor / data.data.wm = the continuous
signal of one bipolar channel each (README: CH1 = motor strip e2e3, CH2 = dlPFC strip e9e11; 200 Hz), uint16 as stored
(values written unchanged as float32; units not stated -> n/a); data.data.trl = triggers [begsample endsample offset value].
Privacy: task.dat_name holds the BCI2000 file name with the recording date (YYYYMMDD); the sourcedata copies are re-saved
with neutral codes replacing the original dat_name/date fields and the MAT header date scrubbed.
Usage: python convert_als_bids.py <sourcedata_dl> <bids root>"""
import json, os, re, shutil, sys
import numpy as np, scipy.io as sio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bids_io_helpers import write_run, wtsv, wjson, sha256_file, scrub_mat_header, mat_strings, flag_strings

SRC, OUT = sys.argv[1], sys.argv[2]
SD = os.path.join(OUT, "sourcedata", "dryad-k9f10"); os.makedirs(SD, exist_ok=True)
report = {"runs": [], "privacy": {}}
D = os.path.join(OUT, "sub-01", "ieeg")
scans = []
for task, fn, lv in (("cursor", "UNP_Target_Task.mat", {1: "low target", 2: "high target"}), ("click", "UNP_Click_Task.mat", None)):
    p = os.path.join(SRC, fn)
    m = sio.loadmat(p, squeeze_me=True, struct_as_record=False)
    d = m["data"]; t = m["task"]
    sig = d.data
    mot = np.asarray(sig.motor).ravel(); wm = np.asarray(sig.wm).ravel()
    assert len(mot) == len(wm)
    trl = np.atleast_2d(np.asarray(sig.trl))
    X = np.stack([mot, wm], axis=1)
    fs = 200.0
    names = ["motor_e2e3", "dlPFC_e9e11"]
    stem = f"sub-01_task-{task}_run-01"
    r = write_run(D, stem, X, fs, names, ["µV", "µV"], ["ECOG", "ECOG"], {  # 1.0.1: nominal µV (BCI2000 SourceChGain 1, offset 0)
        "TaskName": task,
        "TaskDescription": ("Cursor (target) task: one-dimensional cursor control to a low or high target by attempted hand movement (README: trigger 1 = low target, 2 = high target)" if task == "cursor"
                            else "Click task ('MoleTask'): selecting a cell in a 5 x 6 grid by brain clicks generated from attempted hand movement (README)"),
        "PowerLineFrequency": 50,
        "SoftwareFilters": "n/a", "HardwareFilters": "n/a",
        "iEEGReference": "bipolar (README: motor strip contacts e2-e3; dlPFC strip contacts e9-e11)",
        "iEEGPlacementScheme": "Fully implanted subdural strips over the hand motor cortex and dorsolateral prefrontal cortex (article); signals transmitted by the implanted device",
        "Manufacturer": "Medtronic (Activa PC+S; article)",
        "ElectricalStimulation": False,
    }, ch_extra=[{"description": "bipolar signal motor strip e2-e3 (data.data.motor; uint16 values as stored); nominal µV = uncalibrated A/D units (BCI2000 SourceChGain 1, mid-scale offset ~500; independent amplifier per strip, Pels et al. 2019)", "group": "motor_strip", "reference": "bipolar"},
                 {"description": "bipolar signal dlPFC strip e9-e11 (data.data.wm; uint16 values as stored); nominal µV = uncalibrated A/D units (BCI2000 SourceChGain 1, mid-scale offset ~500; independent amplifier per strip, Pels et al. 2019)", "group": "dlPFC_strip", "reference": "bipolar"}],
        comment=f"convert_als_bids.py: Dryad k9f10 {fn} data.data.motor/wm (uint16 -> float32, unchanged)")
    ev = []
    for row in trl:
        b, e, off, val = [int(x) for x in row[:4]]
        ev.append([round((b - 1) / fs, 6), round((e - b + 1) / fs, 6), (lv or {}).get(val, f"trigger {val}"), val, b - 1, off])
    wtsv(os.path.join(D, stem + "_events.tsv"), ["onset", "duration", "trial_type", "value", "sample", "offset_samples"], ev)
    r.update(stem=stem, n_events=len(ev), file=fn)
    report["runs"].append(r); scans.append([f"ieeg/{stem}_ieeg.vhdr", "n/a"])
    # privacy: scrub the day of the recording date in dat_name; re-save
    raw = sio.loadmat(p, squeeze_me=False, struct_as_record=True)
    dn = str(raw["task"]["dat_name"][0, 0][0])
    new = re.sub(r"(20\d\d)(\d\d)(\d\d)(S\d+R\d+)", lambda q: q[1] + q[2] + "01" + q[4], dn)
    report["privacy"][fn] = {"dat_name_original_month": re.search(r"(20\d\d)(\d\d)\d\d", dn).group(1) + "-" + re.search(r"(20\d\d)(\d\d)\d\d", dn).group(2), "dat_name_written": new}
    raw["task"]["dat_name"][0, 0] = np.array([new])
    out = {k: v for k, v in raw.items() if not k.startswith("__")}
    sio.savemat(os.path.join(SD, fn), out, long_field_names=True, do_compression=True)
    b0 = open(os.path.join(SD, fn), "rb").read(); b1, _ = scrub_mat_header(b0); open(os.path.join(SD, fn), "wb").write(b1)
    left = flag_strings(mat_strings(os.path.join(SD, fn)))
    report["privacy"][fn]["flags_after"] = left
    print(stem, json.dumps({k: r[k] for k in ("n_samples", "duration_s", "roundtrip_ok", "n_events")}), dn[:0] + new, left, flush=True)
for fn in ("Read_me_Target_task.txt", "Read_me_Click_task.txt"):
    shutil.copy(os.path.join(SRC, fn), os.path.join(SD, fn))
wtsv(os.path.join(OUT, "sub-01", "sub-01_scans.tsv"), ["filename", "acq_time"], scans)
os.makedirs(os.path.join(OUT, "code"), exist_ok=True)
for fn in (__file__, "bids_io_helpers.py", "bids_common.py"):
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.path.basename(fn)), os.path.join(OUT, "code", os.path.basename(fn)))
json.dump(report, open(os.path.join(OUT, "code", "conversion_report.json"), "w"), indent=1, default=str)
print("CONVERT_DONE")
