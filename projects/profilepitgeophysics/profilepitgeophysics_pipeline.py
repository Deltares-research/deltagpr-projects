"""ProfilePitGeophysics GPR processing pipeline: unzip raw survey, process, QC, and sort into channel subfolders."""

import os
from pathlib import Path

from dotenv import load_dotenv

from deltagpr import (
	clean_gp2_coordinates,
	edit_gp2_headers,
	prepare_from_gpz,
	print_warnings_summary,
	process_gp2,
	sort_gp2_by_channel,
	start_processing_log,
	tracklines_to_shape,
)

load_dotenv()
folder = Path(os.environ["PROFILEPITGEOPHYSICS_FOLDER"])
gpz_file = next(folder.glob("*.gpz"))
deltagpr_dir, gp2_files = prepare_from_gpz(gpz_file)
start_processing_log(deltagpr_dir)


def qc_tracklines(stage: str) -> None:
	tracklines_to_shape(deltagpr_dir, deltagpr_dir / "tracklines" / f"profilepitgeophysics_{stage}.shp")


qc_tracklines("00_raw")

# Edit headers: rewrites the GP2 header fields (here just the GPS latency, 0.05 s)
# so timestamps line up correctly with the recorded positions.
latency = "0.05"
print(f"Editing headers (latency = {latency} s)")
edit_gp2_headers(gp2_files, None, None, None, latency)
qc_tracklines("01_edit_headers")

# Clean coordinates: removes/fixes bad or duplicate GPS coordinates in each GP2 file.
print("Cleaning coordinates")
clean_gp2_coordinates(gp2_files)
qc_tracklines("02_clean_coordinates")

# Apply offsets: applies the antenna/GPS offset values stored in the header to the
# actual position data, then zeroes the offset fields in the header so they aren't applied again.
print("Applying offsets")
process_gp2(gp2_files)
qc_tracklines("03_apply_offsets")

# Sort into channel subfolders named by channel and antenna frequency (e.g. ch1-250mhz).
print("Sorting lines into channel subfolders")
sort_gp2_by_channel(deltagpr_dir, gp2_files)

print("Done")
print_warnings_summary()

# QC: each qc_tracklines() call writes a shapefile to deltagpr_dir/tracklines/profilepitgeophysics_<stage>.shp.
# Drag into QGIS and check that headers, cleaning and offsets each look correct.

