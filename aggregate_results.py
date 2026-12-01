"""
Combine all the sorted result data files into one CSV,
compute some key features of the data,
remove junk columns
"""

import csv
import os
import shutil
from pathlib import Path

data_files = os.listdir("Sorted Data")

csv_data_filepaths = [
    Path("Sorted Data") / x for x in filter(lambda x: x[-4:] == ".csv", data_files)
]
csv_data_filepaths.sort()

original_column_names = [
    "stimulus",
    "word_nonword",
    "length",
    "freq_italian",
    "block",
    "jitter",
    "corr_resp",
    "stimulus_type",
    "stimulus_after",
    "underline",
    "original_it",
    "zipf_en",
    "thisN",
    "thisTrialN",
    "thisRepN",
    "keyboard_resp.keys",
    "keyboard_resp.corr",
    "keyboard_resp.rt",
    "keyboard_resp.duration",
    "trials_loop.thisRepN",
    "trials_loop.thisTrialN",
    "trials_loop.thisN",
    "trials_loop.thisIndex",
    "thisRow.t",
    "notes",
    "piloting",
    "Initial_code.started",
    "Initial_code.stopped",
    "BaseInstr1.started",
    "Baseinstr1_t1.started",
    "Baseinstr1_key.started",
    "BaseInstr1.stopped",
    "BaseInstr2.started",
    "BaseInstr2.stopped",
    "Instructions2.started",
    "text_2.started",
    "text_3.started",
    "Instr2_key.started",
    "Instructions2.stopped",
    "Instr3.started",
    "Instr3.stopped",
    "Fixation.started",
    "Fix_text.started",
    "Fix_text.stopped",
    "Fixation.stopped",
    "trial.started",
    "Word_txt.started",
    "keyboard_resp.started",
    "underline_poly.started",
    "Ntrial_text.started",
    "trial.stopped",
    "trials_loop.keyboard_resp.keys",
    "trials_loop.keyboard_resp.corr",
    "trials_loop.keyboard_resp.rt",
    "trials_loop.keyboard_resp.duration",
    "ISI_post.started",
    "ISI_post_txt.started",
    "poly_resp.started",
    "ISI_post.stopped",
    "ISI_post_txt.stopped",
    "poly_resp.stopped",
    "Word_txt.stopped",
    "keyboard_resp.stopped",
    "underline_poly.stopped",
    "Ntrial_text.stopped",
    "EndRun.started",
    "EndRun_text1.started",
    "EndRun_text2.started",
    "EndRun_text1.stopped",
    "EndRun_text2.stopped",
    "EndRun.stopped",
    "EndExp.started",
    "EndExp_text1.started",
    "EndExp_text2.started",
    "EndExp.stopped",
    "Participant ID Number",
    "Session Number",
    "date",
    "expName",
    "expVersion",
    "psychopyVersion",
    "frameRate",
    "expStart",
]

fieldnames = ["subject", "session", "condition", "LD", "PM", "correct"]


def correct_response(corr, key) -> bool:
    if corr == "nonword" and key == "m":  # noqa: SIM114
        return True
    elif corr == "word" and key == "n":  # noqa: SIM114
        return True
    elif corr == "q" and key == "q":  # noqa: SIM114
        return True
    elif corr == "w" and key == "w":  # noqa: SIM114
        return True
    elif corr == "e" and key == "e":
        return True
    return False


with open("aggregate.csv", "w+") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for filepath in csv_data_filepaths:
        _, sub, _, ses, _, condition, date, time = str(filepath).split("_")

        # Parsing each line of the CSV
        with open(filepath) as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                # if sub == "2" and ses == "1" and condition == "2":
                #     print("rat", row["corr_resp"], row["keyboard_resp.keys"])

                # csvs have like 8 empty lines at the start and 3 more at the end
                if not row["corr_resp"]:
                    continue
                writer.writerow(
                    {
                        "subject": sub,
                        "session": ses,
                        "condition": condition,
                        "LD": row["stimulus_type"] == "ong",
                        "PM": row["stimulus_type"] == "pmcue",
                        "correct": correct_response(
                            row["corr_resp"], row["keyboard_resp.keys"]
                        ),
                    }
                )
