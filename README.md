# deltagpr-projects

This repo contains the project-specific processing scripts that use the generic DeltaGPR library. Keep the library generic in DeltaGPR; keep the survey-specific workflow here.

## What belongs where

- DeltaGPR: generic tools for GP2 cleanup, offsets, QC, and NAP conversion.
- deltagpr-projects: survey/project scripts such as Juka, Drieklinken, and ProfilePitGeophysics.

## Setup

1. Install Pixi: https://pixi.sh/
2. Clone both repositories side by side:
   ```bash
   git clone https://github.com/Deltares-research/DeltaGPR.git
   git clone https://github.com/Deltares-research/deltagpr-projects.git
   ```
3. From the `deltagpr-projects` folder, install the environment:
   ```bash
   pixi install
   ```
4. Copy the example environment file and fill in your local folder paths:
   ```bash
   copy .env_example .env
   ```
   On Linux/macOS:
   ```bash
   cp .env_example .env
   ```
5. Edit `.env` and set the folder variables used by each project, for example:
   ```env
   JUKA_FOLDER=D:/Projects/Juka
   ```

## Use the project scripts

Run a project-specific workflow with Pixi:

```bash
pixi run juka_pipeline
pixi run drieklinken_pipeline
pixi run profilepitgeophysics_pipeline
```

Each script is the reproducible workflow for that survey. If a survey needs a custom antenna height or other project-specific choice, edit that script before running it.

Each pipeline script sets an `antenna_height` variable near the top. This is subtracted from the GNSS heights, because the GGA sentences the GPR records are the antenna position: the receiver only applies the antenna height when its field software stores a topo point, not to the position stream. Verify this per survey and set the variable to `0.0` if the heights are already reduced to ground level. The pipeline then converts the heights from ellipsoidal (ETRS89) to NAP using the NLGEO2018 geoid model.

## Use the generic DeltaGPR tools

From a folder containing one or more `.gpz` files, run:

```bash
pixi shell
cd path/to/folder-with-gpz-files
deltagpr_pipeline
```

This is the generic batch-processing entry point from the `DeltaGPR` library.

The generic executable uses a default antenna height of `1.0 m`. If your survey needs a different value, run:

```bash
deltagpr_pipeline --antenna-height 1.25
```

## AHN conversion

AHN conversion is kept separate from the main processing flow. For Juka:

```bash
pixi run python projects/juka/juka_ahn_convert.py
```

This converts AHN GeoTIFFs to Surfer `.grd` files next to the source TIFFs. The folder holding the TIFFs comes from `JUKA_TIFF_FOLDER` in your `.env`. Existing `.grd` files are skipped, so re-running is harmless.

## Adding a new project

1. Create a new folder under `projects/<project_name>/`.
2. Add the corresponding environment variable to `.env_example` and your local `.env`.
3. Write a project script that loads the folder with `load_dotenv()` and `os.environ["<PROJECT>_FOLDER"]`.
4. Keep the script explicit and reproducible.
