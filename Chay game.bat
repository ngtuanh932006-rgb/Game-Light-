@echo off
cd /d "%~dp0"
.python312\python.exe "THE_CONSEQUENCE_HUD_OVERLAP_FIXED (1)\the_consequence.py"
if errorlevel 1 pause
