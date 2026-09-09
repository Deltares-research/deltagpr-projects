"""One-off conversion of AHN GeoTIFFs to Surfer .grd for Juka. # Download AHN from: 
https://basisdata.nl/hwh-ahn/AUX/bladwijzer/index.html?x=155000&y=463000&z=9&index=KM
Use the newest available AHN (5 or 6) and choose the Maaiveld model with 1/2 m resolution."""

import os
from dotenv import load_dotenv
from deltagpr import ahn_tiffs_to_grd
load_dotenv()

print("Converting AHN tiffs to .grd")
ahn_tiffs_to_grd(os.environ["JUKA_TIFF_FOLDER"])
print("Done")
