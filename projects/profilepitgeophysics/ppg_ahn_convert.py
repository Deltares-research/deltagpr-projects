"""Recursively convert Juka AHN GeoTIFFs to Surfer .grd files.

Download AHN from:
https://basisdata.nl/hwh-ahn/AUX/bladwijzer/index.html?x=155000&y=463000&z=9&index=KM
Use the newest available AHN (5 or 6) and choose the Maaiveld model with 1/2 m resolution."""

import os

from dotenv import load_dotenv

from deltagpr import ahn_tiffs_to_grd

load_dotenv()

juka_folder = os.environ["PROFILEPITGEOPHYSICS_FOLDER"]

converted = ahn_tiffs_to_grd(
    juka_folder,
    select_x_min=86_135,
    select_x_max=86_565,
    select_y_min=410_000,
    select_y_max=410_600,
    recursive=True,
    name_contains="AHN",
)

print(f"Converted {len(converted)} AHN TIFF(s) to .grd")
