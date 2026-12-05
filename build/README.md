# How the notebooks are built

The notebooks are generated, not edited by hand. Edit the sources here and rebuild.

| File | Role |
|---|---|
| `*_1.txt`, `*_2.txt`, ... | the text and code of a sheet, as cells |
| `*_figs.py` | the diagrams of a sheet, drawn in code |
| `svgkit.py` | the small drawing kit: boxes, badges, right-angle connectors |
| `style.py` | turns markdown into the styled panels, tables and callouts |
| `build.py` | assembles a notebook, runs every cell, writes the SVG files |
| `make_docs.py` | writes the top-level README and the guides from the sources |
| `build_all.sh` | rebuilds everything |

Source prefixes: `py` Python, `ma` maths, `st` statistics, `ml` machine learning, `dl` deep learning, `cv` computer vision, `nl` NLP, `ga` generative AI, `ai` the AI big picture.

## Cell markers in the source files

```
#%% md            a text cell (markdown)
#%% plan <title>  a numbered plan card; one "1. step" per line
#%% code          a code cell; it is executed at build time
#%% fig <name>    a diagram from the sheet's *_figs.py
```

## Rebuild

```bash
pip install -r ../requirements.txt nbformat nbclient ipykernel
bash build_all.sh
```

A build fails if any cell raises an error, so a notebook that builds is a notebook that runs.
