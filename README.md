# SWYNEX Task 4 — Document Prototype
Software-only sensor-monitor prototype documentation based on the supplied fictional 24-row practice dataset.

## Files
`practice-data.csv` original input; `data-dictionary.csv` field meanings; `prototype_demo.py` runnable standard-library demo; `prototype-output.csv` derived states; `prototype-documentation.pdf` report; `virtual-wiring-diagram.svg` conceptual data flow; `validation-template-completed.csv` test record; `validation-evidence.txt` and `execution-log.txt` evidence; `assumptions-decisions.md` decisions; `empty-test.csv` and `constraint-violation-test.csv` synthetic tests.

## Run
Requires Python 3.9+. Open a terminal in this folder and run `python prototype_demo.py`. No third-party packages are required.

## Rule and result
`ALERT` when `value > threshold`, otherwise `NORMAL`. Baseline run: 24 valid records, 13 ALERT, 11 NORMAL, 0 invalid.

## Virtual architecture
Virtual sensor values → CSV input → parser/validator → threshold comparison → NORMAL/ALERT → CSV output. This is a logical diagram, not physical wiring.

## Limitations
No physical sensors, ADC, microcontroller, GPIO, calibration, noise model, communication protocol, or certified safety thresholds are included. Not for production or safety-critical control.
