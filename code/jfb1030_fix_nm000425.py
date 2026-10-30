"""jfb1030 fix for nm000425 (external review by J. Gadonneix, Oct 2026; NEMAR issue #1). Idempotent; run from the dataset root:
    python code/jfb1030_fix_nm000425.py
The µV label of version 1.0.1 rests on the BCI2000 parameter SourceChGain = 1 ('A/D units -> muV') with offset 0; the stored
uint16 values sit at a mid-scale level (measured in a Voyager Job, S5-G2 evidence g2ev1: click run motor 345-788, mean 507;
dlPFC 466-633, mean 545; cursor run motor mean 504, dlPFC mean 545), and Pels et al. 2019 (Clin Neurophysiol,
doi:10.1016/j.clinph.2019.07.020, PMC6880281, Fig. 3 legend, verified Oct 2026) state that "motor and dlPFC-strips have
independent analog amplifiers on the device, therefore the absolute HFB-power values of motor and dlPFC cannot be compared".
So the unit stays µV (what the recording software declares) but is documented as nominal: uncalibrated A/D units.
Edits: README Contents line (was still 'units and scaling not stated; n/a', stale since 1.0.1) and Units section; channels.tsv
descriptions of the two channels; CHANGES. No data or header change.
"""
import csv, glob, io, os, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
changed = []
rd = open("README", encoding="utf-8").read()
R1 = ("  continuous signals `data.data.motor` / `data.data.wm`, uint16 values as stored (units and scaling not stated; n/a).\n",
      "  continuous signals `data.data.motor` / `data.data.wm`, uint16 values as stored; unit nominal µV, i.e. uncalibrated A/D\n"
      "  units (see Units below).\n")
if R1[1] not in rd:
    assert R1[0] in rd, "README contents anchor not found"
    rd = rd.replace(R1[0], R1[1], 1); changed.append("README")
SEC = """
## Nominal µV: uncalibrated A/D units (Oct 2026)
The µV in channels.tsv and the .vhdr headers is nominal. It comes from the recording software's parameter SourceChGain = 1
('A/D units -> muV') with offset 0, not from a calibration of the implanted device: the stored values are unsigned A/D units at
a mid-scale level (click run: motor_e2e3 345-788, mean 507; dlPFC_e9e11 466-633, mean 545; cursor run: means 504 and 545),
and the two strips have separate amplifiers ("motor and dlPFC-strips have independent analog amplifiers on the device, therefore
the absolute HFB-power values of motor and dlPFC cannot be compared"; Pels et al. 2019, Clin Neurophysiol,
doi:10.1016/j.clinph.2019.07.020, Fig. 3 legend). Use the signals for relative measures within a channel (e.g. power changes
between task and rest); do not compare absolute amplitudes between the two channels or with other datasets, and remove the
DC level before analysis.
"""
if "## Nominal µV: uncalibrated A/D units" not in rd:
    rd = rd.rstrip("\n") + "\n" + SEC
    if "README" not in changed:
        changed.append("README")
if "README" in changed:
    open("README", "w", encoding="utf-8").write(rd)
ADD = "; nominal µV = uncalibrated A/D units (BCI2000 SourceChGain 1, mid-scale offset ~500; independent amplifier per strip, Pels et al. 2019)"
for f in sorted(glob.glob("sub-*/ieeg/*_channels.tsv")):
    rows = list(csv.reader(open(f, encoding="utf-8"), delimiter="\t"))
    j = rows[0].index("description"); mod = False
    for r in rows[1:]:
        if r[j].endswith("uint16 values as stored)") :
            r[j] = r[j] + ADD; mod = True
    if mod:
        buf = io.StringIO(); csv.writer(buf, delimiter="\t", lineterminator="\n").writerows(rows)
        open(f, "w", encoding="utf-8").write(buf.getvalue()); changed.append(f)
# converter: align with 1.0.1 (units µV, set on 18 Oct 2026 by a post-conversion fix) and this note
CV = "code/b3w10_convert_als.py"
src = open(CV, encoding="utf-8").read()
for old, new in (('r = write_run(D, stem, X, fs, names, ["n/a", "n/a"], ["ECOG", "ECOG"], {',
                  'r = write_run(D, stem, X, fs, names, ["µV", "µV"], ["ECOG", "ECOG"], {  # 1.0.1: nominal µV (BCI2000 SourceChGain 1, offset 0)'),
                 ('(data.data.motor; uint16 values as stored)"', '(data.data.motor; uint16 values as stored)' + ADD + '"'),
                 ('(data.data.wm; uint16 values as stored)"', '(data.data.wm; uint16 values as stored)' + ADD + '"')):
    if new in src:
        continue
    assert old in src, "converter anchor not found: " + old[:60]
    src = src.replace(old, new, 1)
    if CV not in changed:
        changed.append(CV)
if CV in changed:
    open(CV, "w", encoding="utf-8").write(src)
ch = open("CHANGES", encoding="utf-8").read()
bullet = ("  - (Oct 2026, external review by J. Gadonneix, issue #1) README and channels.tsv descriptions: the µV label is nominal "
          "(BCI2000 SourceChGain 1 = uncalibrated A/D units; mid-scale offset ~500; independent amplifier per strip, Pels et al. 2019); "
          "stale 'units n/a' sentence in README Contents corrected. Units, data and headers unchanged (code/jfb1030_fix_nm000425.py).")
if bullet not in ch:
    lines = ch.split("\n"); i = 1
    while i < len(lines) and lines[i].startswith("  "):
        i += 1
    lines.insert(i, bullet); open("CHANGES", "w", encoding="utf-8").write("\n".join(lines)); changed.append("CHANGES")
print("changed:", changed if changed else "nothing (already applied)")
