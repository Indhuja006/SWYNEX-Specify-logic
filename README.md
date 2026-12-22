# SWYNEX Technologies – VLSI Design Internship
## Task 1: Specify Logic

### Project Description
This project simulates a simple digital controller using Python. It includes a truth table, practice-data results, and validation test results.

### Tools Used
- Python
- IDLE / Python Editor
- Microsoft Excel
- GitHub

### Input Files
- practice-data.csv
- data-dictionary.csv

### Output Files
- truth_table.csv
- practice-results.csv
- validation-results.csv

### Logic Used
The assumed Boolean logic is:

Y = NOT reset AND enable AND input_a AND input_b

### Assumptions
- Inputs are binary (0 or 1).
- Reset is active HIGH.
- Reset is assumed to be synchronous and evaluated at the rising clock edge.
- The Python simulation evaluates the Boolean logic; it does not model actual clock timing or hardware.

### Validation
Five test cases are included to check normal operation, reset, disabled enable, missing input, and invalid input.

### Limitations
This is a software-based logic simulation for practice. It is not a physical hardware implementation.