"""Juka GPR processing pipeline: unzip raw survey, flatten GP2 files, process, QC."""

import os
from pathlib import Path

from dotenv import load_dotenv

from deltagpr import list_gp2_files, prepare_from_gpz, tracklines_to_shape
from deltagpr.clean_coordinates import clean_gp2_coordinates_in_place
from deltagpr.headers import edit_gp2_headers_in_place
from deltagpr.offsets import process_gp2_in_place

load_dotenv()
folder = Path(os.environ["JUKA_FOLDER"])
deltagpr_dir = prepare_from_gpz(next(folder.glob("*.gpz")), folder / "deltagpr")


def qc_tracklines(stage: str) -> None:
    tracklines_to_shape(deltagpr_dir, deltagpr_dir / "tracklines" / f"juka_{stage}.shp")


qc_tracklines("00_raw")

print("Editing headers (latency = 0.05 s)")
for path in list_gp2_files(deltagpr_dir):
    edit_gp2_headers_in_place(path, None, None, None, "0.05")
qc_tracklines("01_edit_headers")

print("Cleaning coordinates")
for path in list_gp2_files(deltagpr_dir):
    clean_gp2_coordinates_in_place(path)
qc_tracklines("02_clean_coordinates")

print("Applying offsets")
for path in list_gp2_files(deltagpr_dir):
    process_gp2_in_place(path)
qc_tracklines("03_apply_offsets")

print("Done")

