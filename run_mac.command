#!/bin/bash
# Run 38NC RFP Builder from source on macOS (double-click in Finder).
cd "$(dirname "$0")"
if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt
fi
.venv/bin/python -m rfp_builder
