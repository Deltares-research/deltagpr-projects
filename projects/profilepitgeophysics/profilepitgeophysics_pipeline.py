"""ProfilePitGeophysics GPR processing pipeline: unzip raw survey, process, QC, and sort into channel subfolders."""

import os
from pathlib import Path

from dotenv import load_dotenv

from deltagpr import (
	clean_gp2_coordinates,
	edit_gp2_headers,
	gp2_heights_to_nap,
	prepare_from_gpz,
	print_warnings_summary,
	process_gp2,
	sort_gp2_by_channel,
	start_processing_log,
	tracklines_to_shape,
)

load_dotenv()
folder = Path(os.environ["PROFILEPITGEOPHYSICS_FOLDER"])

# CHECK THIS PER SURVEY. This script assumes the GGA heights in the .gp2 files are
# the GNSS antenna position and have NOT been reduced to ground level, so the
# antenna height below is subtracted here. Verify it before trusting the heights:
# the Topcon applies the antenna height when it stores a topo point, but not to the
# position stream the GPR records. Set to 0.0 if the heights are already reduced.
antenna_height = 1.00

gpz_file = next(folder.glob("*.gpz"))
deltagpr_dir, gp2_files = prepare_from_gpz(gpz_file)
start_processing_log(deltagpr_dir)


def qc_tracklines(stage: str) -> None:
	tracklines_to_shape(deltagpr_dir, deltagpr_dir / "tracklines" / f"profilepitgeophysics_{stage}.shp")


qc_tracklines("00_raw")

# Edit headers: rewrites the GP2 header fields (GPS latency 0.05 s and the vertical
# antenna offset) so timestamps line up correctly with the recorded positions and the
# heights get reduced to ground level by the offset step below.
latency = "0.05"
print(f"Editing headers (latency = {latency} s, z offset = {antenna_height:.2f} m)")
edit_gp2_headers(gp2_files, None, None, f"{antenna_height:.2f}", latency)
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

# Convert GGA heights from ellipsoidal (ETRS89) to NAP using the NLGEO2018 geoid model.
print("Converting heights to NAP")
gp2_heights_to_nap(gp2_files)

# Sort into channel subfolders named by channel and antenna frequency (e.g. ch1-250mhz).
print("Sorting lines into channel subfolders")
sort_gp2_by_channel(deltagpr_dir, gp2_files)

print("Done")
print_warnings_summary()

# QC: each qc_tracklines() call writes a shapefile to deltagpr_dir/tracklines/profilepitgeophysics_<stage>.shp.
# Drag into QGIS and check that headers, cleaning and offsets each look correct.

