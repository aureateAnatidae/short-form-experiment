"""Clearly label the files by subject, session, and condition number"""

import os
import shutil

data_files = os.listdir("Unsorted Data")

# Consider only the files with a ".csv" file extension
csv_data_files = list(filter(lambda x: x[-4:] == ".csv", data_files))


def parse_recording_filename(filename: str):
    """
    Interpret a data file name into subject, session number, condition
    """
    tokens = filename.split("_")
    metadata = {
        "subject": None,
        "session": None,
        "condition": None,
    }

    if tokens[0].isdigit():
        # This is the subject no.
        metadata["subject"] = tokens[0]

    if tokens[1].isdigit():
        # This is the session no.
        metadata["session"] = tokens[1]

    if tokens[2].isdigit():
        # This is the condition no.
        # If the condition no. is not available, then it's condition 1.
        metadata["condition"] = tokens[2]
    else:
        metadata["condition"] = 1

    shutil.copyfile(
        f"Unsorted Data/{filename}",
        f"Sorted Data/sub_{metadata['subject']}_ses_{metadata['session']}_condition_{metadata['condition']}_{tokens[-2]}_{tokens[-1]}",
    )

    return metadata

map(parse_recording_filename, csv_data_files)


# labelled_csv_data_files = list()
# labelled_csv_data_files.sort(key=lambda x: x["subject"])
