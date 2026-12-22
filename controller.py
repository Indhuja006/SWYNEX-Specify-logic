import csv
import itertools
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)


# Digital controller logic
def digital_controller(reset, enable, input_a, input_b):

    values = [reset, enable, input_a, input_b]

    for value in values:

        if value is None or str(value).strip() not in ("0", "1"):
            raise ValueError("Invalid or missing binary input")

    return (1 - int(reset)) * int(enable) * int(input_a) * int(input_b)


# --------------------------------
# 1. GENERATE TRUTH TABLE
# --------------------------------

truth_table = []

for r, e, a, b in itertools.product([0, 1], repeat=4):

    output = digital_controller(r, e, a, b)

    truth_table.append([r, e, a, b, output])


with open(OUTPUT_DIR / "truth_table.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Reset", "Enable", "Input_A", "Input_B", "Output"])

    writer.writerows(truth_table)


# --------------------------------
# 2. GENERATE PRACTICE RESULTS
# --------------------------------

practice_results = []

with open(INPUT_DIR / "practice-data.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        observed = digital_controller(
            row["reset"],
            row["enable"],
            row["input_a"],
            row["input_b"]
        )

        expected = int(row["expected_output"])

        status = "PASS" if expected == observed else "FAIL"

        practice_results.append([
            row["case_id"],
            expected,
            observed,
            status
        ])


with open(OUTPUT_DIR / "practice-results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Case_ID", "Expected_Output",
        "Observed_Output", "Status"
    ])

    writer.writerows(practice_results)


# --------------------------------
# 3. GENERATE VALIDATION RESULTS
# --------------------------------

tests = [
    ("T01", "Normal operation", 0, 1, 1, 1, "1"),
    ("T02", "Reset active", 1, 1, 1, 1, "0"),
    ("T03", "Enable disabled", 0, 0, 1, 1, "0"),
    ("T04", "Missing input", 0, 1, "", 1, "REJECTED"),
    ("T05", "Invalid binary input", 0, 1, 2, 1, "REJECTED")
]

validation_results = []

for test_id, description, r, e, a, b, expected in tests:

    try:

        observed = str(digital_controller(r, e, a, b))

    except ValueError:

        observed = "REJECTED"

    status = "PASS" if observed == expected else "FAIL"

    validation_results.append([
        test_id,
        description,
        expected,
        observed,
        status
    ])


with open(OUTPUT_DIR / "validation-results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Test_ID",
        "Description",
        "Expected",
        "Observed",
        "Status"
    ])

    writer.writerows(validation_results)


# --------------------------------
# DISPLAY RESULTS
# --------------------------------

print("\nDIGITAL CONTROLLER SIMULATION")
print("-----------------------------")

print("Truth table rows:", len(truth_table))

print("Practice records:", len(practice_results))

print("Practice tests passed:",
      sum(row[3] == "PASS" for row in practice_results))

print("\nVALIDATION RESULTS")

for result in validation_results:
    print(result)

print("\nAll three CSV files generated successfully!")
