"""Juka GPR processing pipeline: unzip raw survey, flatten GP2 files, process, QC."""

import os
import shutil
import zipfile
from pathlib import Path

from dotenv import load_dotenv

from deltagpr.clean_coordinates import clean_gp2_coordinates_in_place
from deltagpr.headers import edit_gp2_headers_in_place
from deltagpr.offsets import process_gp2_in_place
from deltagpr.tracklines import tracklines_to_shape

load_dotenv()
folder = Path(os.environ["JUKA_FOLDER"])
deltagpr_dir = folder / "deltagpr"
deltagpr_dir.mkdir(exist_ok=True)

# the .gpz file is actually a zip archive
gpz_file = next(folder.glob("*.gpz"))
extract_dir = folder / gpz_file.stem
with zipfile.ZipFile(gpz_file) as archive:
    archive.extractall(extract_dir)

# flatten files from each Lineset subfolder into deltagpr/ (skip the subfolders themselves)
lineset_dir = next(p for p in extract_dir.rglob("*") if p.is_dir() and p.name.lower() == "lineset")
for subfolder in lineset_dir.iterdir():
    if subfolder.is_dir():
        for file in subfolder.iterdir():
            if file.is_file():
                shutil.copy2(file, deltagpr_dir / file.name)


def gp2_files() -> list[Path]:
    return sorted(p for p in deltagpr_dir.iterdir() if p.suffix.lower() == ".gp2")


def qc_tracklines(stage: str) -> None:
    tracklines_to_shape(deltagpr_dir, deltagpr_dir / "tracklines" / f"juka_{stage}.shp")


qc_tracklines("00_raw")

print("Editing headers (latency = 0.05 s)")
for path in gp2_files():
    edit_gp2_headers_in_place(path, None, None, None, "0.05")
qc_tracklines("01_edit_headers")

print("Cleaning coordinates")
for path in gp2_files():
    clean_gp2_coordinates_in_place(path)
qc_tracklines("02_clean_coordinates")

print("Applying offsets")
for path in gp2_files():
    process_gp2_in_place(path)
qc_tracklines("03_apply_offsets")

print("Done")
