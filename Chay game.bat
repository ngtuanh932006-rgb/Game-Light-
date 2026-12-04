@echo off
setlocal
cd /d "%~dp0"
set "GAME=%~dp0THE_CONSEQUENCE_HUD_OVERLAP_FIXED (1)\the_consequence.py"
set "PYTHON_FOUND=0"

if exist ".python312\python.exe" (
	set "PYTHON_FOUND=1"
	".python312\python.exe" -c "import pygame" >nul 2>&1
	if not errorlevel 1 (
		".python312\python.exe" "%GAME%"
		if errorlevel 1 pause
		exit /b
	)
)

where py >nul 2>&1
if not errorlevel 1 (
	set "PYTHON_FOUND=1"
	py -3.12 -c "import pygame" >nul 2>&1
	if not errorlevel 1 (
		py -3.12 "%GAME%"
		if errorlevel 1 pause
		exit /b
	)
	py -3 -c "import pygame" >nul 2>&1
	if not errorlevel 1 (
		py -3 "%GAME%"
		if errorlevel 1 pause
		exit /b
	)
)

where python >nul 2>&1
if not errorlevel 1 (
	set "PYTHON_FOUND=1"
	python -c "import pygame" >nul 2>&1
	if not errorlevel 1 (
		python "%GAME%"
		if errorlevel 1 pause
		exit /b
	)
)

echo Khong tim thay moi truong de chay game.
if "%PYTHON_FOUND%"=="0" (
	echo Hay cai Python 3 tu python.org va chon "Add Python to PATH".
) else (
	echo Python da co nhung chua cai Pygame.
	echo Mo Command Prompt tai thu muc game va chay: py -m pip install pygame
)
echo Hay dam bao da giai nen day du game va thu muc the_consequence_assets.
pause
