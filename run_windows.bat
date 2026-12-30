@echo off
title ResearchForge Academic
cd /d "%~dp0"
python --version >nul 2>&1
if errorlevel 1 (
 echo Install Python 3.10+ from https://www.python.org/downloads/ and enable Add Python to PATH.
 pause
 exit /b 1
)
start "" http://127.0.0.1:8765
python app.py
pause
