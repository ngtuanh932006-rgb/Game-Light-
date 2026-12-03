@echo off
cd /d "%~dp0"
set "PYTHON=%~dp0..\.python312\python.exe"
if not exist "%PYTHON%" set "PYTHON=python"
"%PYTHON%" -c "import flask" >nul 2>nul
if errorlevel 1 (
  echo Flask chua duoc cai dat. Dang cai dat Flask...
  "%PYTHON%" -m pip install -r requirements.txt
  if errorlevel 1 (
    echo Cai Flask that bai. Hay kiem tra ket noi Internet.
    pause
    exit /b 1
  )
)
echo Dang mo THE CONSEQUENCE Web. Giu cua so nay mo trong luc choi.
"%PYTHON%" app.py
echo Web server da dung.
pause
