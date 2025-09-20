# enose-drift (setup)

This repo is structured for a VS Code ↔ Google Colab compatible workflow.
- Edit locally in VS Code (Jupyter extension).
- Open the same notebooks in Colab (File → Open Notebook → GitHub / Upload).

## Folders
- `configs/`: YAML configs.
- `data/`: raw/interim/processed data.
- `src/`: python modules.
- `notebooks/`: Jupyter notebooks.
- `runs/`: logs/outputs.

## Quick start
1) Open `notebooks/00_setup.ipynb` in VS Code or Colab.
2) Run the first 3 cells (env detection, install deps, version log).
3) Adjust `DATA_DIR` and put datasets under `data/raw` (VS Code) or `/content/data` (Colab).
