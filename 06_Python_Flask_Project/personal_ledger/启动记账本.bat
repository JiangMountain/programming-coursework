@echo off
cd /d "%~dp0"
title Personal Ledger - keep this window open
echo ==================================================
echo   Personal Ledger is starting...
echo   The browser will open automatically in 1-2 seconds.
echo   Keep this window open while using. Press Ctrl+C to stop.
echo ==================================================
python -c "import flask" >nul 2>nul
if not errorlevel 1 goto run_python
py -3 -c "import flask" >nul 2>nul
if not errorlevel 1 goto run_py

echo First run: installing Flask, please wait...
python -m pip install -r requirements.txt >nul 2>nul
if not errorlevel 1 goto run_python
py -3 -m pip install -r requirements.txt
if errorlevel 1 goto fail
goto run_py

:run_python
python main.py
goto end

:run_py
py -3 main.py
goto end

:fail
echo.
echo Failed to start: Python 3.10+ with Flask is required.
echo Please install Python from python.org and run this file again.
pause
exit /b 1

:end
if errorlevel 1 pause
