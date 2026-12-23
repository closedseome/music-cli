#!/usr/bin/env bash
python3 main.py --help
python3 main.py -i data/tracks.json -o data/output.json --genre rock --max-seconds 200 -v
python3 main.py -i data/tracks.json --bpm-range 90 130 --mode analyze
python3 main.py -i data/tracks.json --mode stats
