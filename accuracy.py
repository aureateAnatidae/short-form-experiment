"""Compute the accuracy of the LD and the PM case, then split between baseline, pretest, posttest"""

import csv
from collections import defaultdict

format1 = ["ID", "session", "condition", "LD_accuracy", "PM_accuracy"]
format2 = [
    "ID",
    "condition",
    "baseline_LD_acc",
    "pretest_LD_acc",
    "posttest_LD_acc",
    "pretest_PM_acc",
    "posttest_PM_acc",
]

# Session 1: Baseline, Session 2: Pretest, Session 3: Posttest
session_names = {"1": "baseline", "2": "pretest", "3": "posttest"}


def accuracy(correct: list[bool]) -> float | str:
    # Blank when there were no trials of that type (e.g. no PM trials in baseline,
    # or a missing session file)
    if not correct:
        return ""
    return sum(correct) / len(correct)


# (subject, session, condition) -> list of correct values, split by trial type
ld_correct = defaultdict(list)
pm_correct = defaultdict(list)

with open("aggregate.csv") as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        key = (row["subject"], row["session"], row["condition"])
        correct = row["correct"] == "True"
        if row["LD"] == "True":
            ld_correct[key].append(correct)
        elif row["PM"] == "True":
            pm_correct[key].append(correct)

keys = sorted(
    set(ld_correct) | set(pm_correct),
    key=lambda k: (int(k[0]), int(k[2]), int(k[1])),
)

# Format 1: one row per subject, session, condition
with open("accuracy_by_session.csv", "w+") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=format1)
    writer.writeheader()

    for sub, ses, condition in keys:
        key = (sub, ses, condition)
        writer.writerow(
            {
                "ID": sub,
                "session": ses,
                "condition": condition,
                "LD_accuracy": accuracy(ld_correct[key]),
                "PM_accuracy": accuracy(pm_correct[key]),
            }
        )

# Format 2: one row per subject, condition, with the sessions split into columns
subject_conditions = sorted(
    {(sub, condition) for sub, _, condition in keys},
    key=lambda k: (int(k[0]), int(k[1])),
)

with open("accuracy.csv", "w+") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=format2)
    writer.writeheader()

    for sub, condition in subject_conditions:
        row = {"ID": sub, "condition": condition}
        for ses, name in session_names.items():
            key = (sub, ses, condition)
            row[f"{name}_LD_acc"] = accuracy(ld_correct[key])
            # Baseline has no PM task
            if name != "baseline":
                row[f"{name}_PM_acc"] = accuracy(pm_correct[key])
        writer.writerow(row)
