# deltagpr-projects

[![License: MIT](https://img.shields.io/pypi/l/imod)](https://choosealicense.com/licenses/mit)
[![Lifecycle: experimental](https://lifecycle.r-lib.org/articles/figures/lifecycle-experimental.svg)](https://lifecycle.r-lib.org/articles/stages.html)
[![Formatting: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

<img src="docs/deltagpr_logo.png" alt="DeltaGPR Logo" width="100" align="left">

This repo keeps the [`deltagpr`](https://github.com/Deltares-research/DeltaGPR) library itself clean and generic, while storing the **project-specific processing flows** that use it here. Every survey/project gets its own folder under `projects/` with an explicit script that documents how that survey was processed. These scripts are intentionally editable project records, so non-standard choices remain reproducible later.

<br clear="left"/>

## Structure

```
projects/
    <project_name>/
   <script>.py   # reproducible processing flow for that project
```

## Setup

1. Install [pixi](https://pixi.sh/) if you don't have it yet.
2. Clone this repo next to your local `DeltaGPR` clone (the pypi dependency
   points at `../DeltaGPR`).
3. From the repo root, install the environment:
   ```
   pixi install
   ```
4. Copy the environment template and fill in your local data folders:
   ```
   copy .env_example .env
   ```
   On Linux, use:
   ```
   cp .env_example .env
   ```

   Edit `.env` and replace the dummy paths with the real folders on your
   machine for each project (e.g. `JUKA_FOLDER=D:\Projects\Juka`).
   `.env` is gitignored, so your local paths are never committed.
5. Run a project script with pixi, e.g.:
   ```
   pixi run juka_pipeline
   ```

   Available project tasks are:
   ```
   pixi run drieklinken_pipeline
   pixi run juka_pipeline
   pixi run profilepitgeophysics_pipeline
   ```

   To run the generic DeltaGPR pipeline command from this environment, open a
   Pixi shell, move to a folder with one or more `.gpz` files, and use:
   ```
   pixi shell
   cd path/to/folder-with-gpz-files
   deltagpr_pipeline
   ```

   The standalone Windows executable is built from the sibling `DeltaGPR` repo as
   `dist/deltagpr_pipeline.exe`; copy it next to the `.gpz` files you want to
   process. A native Linux executable must be built on Linux and is written as
   `dist/deltagpr_pipeline`.

## Adding a new project

1. Create a new folder under `projects/<project_name>/`.
2. Add an environment variable for its input folder to `.env_example` (with a
   dummy value like `your/project/folder`) and to your own `.env`.
3. Write the processing script with the exact processing steps for that project,
   loading the folder with `load_dotenv()` and `os.environ["<PROJECT>_FOLDER"]`
   instead of a hardcoded path.
