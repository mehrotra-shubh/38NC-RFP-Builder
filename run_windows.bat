@echo off
REM Run 38NC RFP Builder from source on Windows (no build needed).
cd /d "%~dp0"
if not exist .venv (
  py -3 -m venv .venv
  .venv\Scripts\pip install -r requirements.txt
)
.venv\Scripts\python -m rfp_builder
