"""Download Mars RIMFAX radar data from NASA PDS and convert it to SEG-Y.

Find sols with RIMFAX data in the catalog:
https://pds-geosciences.wustl.edu/m2020/urn-nasa-pds-mars2020_rimfax/document/rimfax_calibrated_data_catalog.csv
"""

import os

from dotenv import load_dotenv

from deltagpr import rimfax_to_segy

load_dotenv()

output_folder = os.environ["MARS_RIMFAX_FOLDER"]

# Mission sols (Mars days) to download, e.g. [725] or [725, 726, 727].
sols = [725]

# Sounding modes to export: any of "shallow", "surface", "deep".
modes = ["shallow", "surface", "deep"]

written = rimfax_to_segy(sols, output_folder, modes=modes)

print(f"Wrote {len(written)} SEG-Y file(s) to {output_folder}")
for path in written:
    print(f"  {path.name}")
