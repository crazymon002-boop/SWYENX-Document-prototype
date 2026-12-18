# Assumptions and decisions
- Software-only virtual prototype; no hardware was assembled or deployed.
- Dataset is fictional. Units, calibration, accuracy, electrical limits and safe operating ranges are not supplied and are not invented.
- Accepted sensor labels: voltage, current, temperature. Accepted statuses: open, pending, closed.
- ALERT only when value > threshold; equality is NORMAL. Source status is retained but does not control the threshold result.
- Negative values/thresholds are rejected as a generic data-quality rule for this demonstration, not as a universal physical-sensor rule.
- ISO-8601 timestamps are required. Sample IDs remain text. Original input is preserved; output is separate.
- T02/T03 are labeled synthetic validation-only inputs.
