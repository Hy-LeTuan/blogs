#! /bin/bash

python main.py rd short_equations.txt && \
python main.py rd long_equations.txt && \
python main.py pratt short_equations.txt && \
python main.py pratt long_equations.txt
