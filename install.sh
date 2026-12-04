#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed fisch-overview-2026
# page-zxna-476506
