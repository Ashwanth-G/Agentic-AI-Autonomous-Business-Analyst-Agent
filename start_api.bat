@echo off
cd /d "%~dp0"
echo Starting API from: %CD%
echo.
python api.py
pause
