#!/usr/bin/env bash
# Rebuild every notebook, its diagrams and the README files. Run from this folder.
set -e
OUT=..
b() { nb=$1; figs=$2; assets=$3; shift 3; python3 build.py "$OUT/$nb.ipynb" "$figs" "$OUT/assets/$assets" "$@"; }
b 01-python-essentials              py_figs 01-python           py_1.txt py_2.txt
b 02-maths-for-data-science         ma_figs 02-maths            ma_1.txt ma_2.txt
b 03-statistics                     st_figs 03-statistics       st_1.txt st_2.txt st_3.txt
b 04-machine-learning               ml_figs 04-machine-learning ml_1.txt ml_2.txt ml_3.txt ml_4.txt ml_5.txt
b 05-deep-learning                  dl_figs 05-deep-learning    dl_1.txt dl_2.txt
b 06-computer-vision                cv_figs 06-computer-vision  cv_1.txt cv_2.txt
b 07-natural-language-processing    nl_figs 07-nlp              nl_1.txt nl_2.txt
b 08-generative-ai-llms-rag-agents  ga_figs 08-generative-ai    ga_1.txt ga_2.txt
b 09-ai-big-picture                 ai_figs 09-ai               ai_1.txt
python3 make_docs.py "$OUT"
