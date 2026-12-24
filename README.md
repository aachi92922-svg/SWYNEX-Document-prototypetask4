# SWYNEX Task 4: Document Prototype (Sensor Monitor, simulated)

## Workflow
Task 1 interface -> Task 2 simulator -> Task 3 tests -> this documentation

practice-data.csv + wiring.csv -> validate_prototype.py -> validation-results.csv

## Files
- prototype-documentation.md: virtual wiring and limitations (main output)
- wiring.csv: pin table
- validate_prototype.py: 3 checks
- simulator.py: Task 2 logic, unchanged
- practice-data.csv, data-dictionary.csv, mock-input.json: supplied inputs, unchanged
- test-missing.csv, test-invalid.csv: synthetic test inputs
- validation-results.csv, test-log.txt: evidence

## Run
    python validate_prototype.py

## Assumptions
- Units V, A, degC; range 0-100 (chosen practice limit).
- Arduino Uno and 0-5 V sensor modules, design only.

## Limitations
See prototype-documentation.md. The checks cover the logic and pin mapping, not electronics.

## Tools
- Python 3, GitHub
- Created with help from an AI assistant (Claude)
