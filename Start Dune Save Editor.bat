@echo off
setlocal EnableExtensions
cd /d "%~dp0"

rem Starts the Dune Awakening Save Editor. Installs Python 3.11+ first if it is missing.
rem Run with --check to only report what would happen (nothing is installed or launched).

set "PY="
call :find_python
if defined PY goto launch

echo Python 3.11 or newer was not found.
if /i "%~1"=="--check" (
    echo [check] Python would be installed now.
    exit /b 0
)

echo Installing Python 3.12 for the current user...
where winget >nul 2>nul
if not errorlevel 1 (
    winget install -e --id Python.Python.3.12 --scope user --silent --accept-package-agreements --accept-source-agreements
) else (
    echo winget is not available; downloading the installer from python.org...
    set "INSTALLER=%TEMP%\python-3.12.8-amd64.exe"
    curl.exe -L --fail -o "%TEMP%\python-3.12.8-amd64.exe" https://www.python.org/ftp/python/3.12.8/python-3.12.8-amd64.exe
    if errorlevel 1 goto install_failed
    "%TEMP%\python-3.12.8-amd64.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_launcher=0 Include_test=0
    del "%TEMP%\python-3.12.8-amd64.exe" >nul 2>nul
)

rem A fresh install is not on PATH for this window yet, so look in the default location.
call :find_python
if not defined PY if exist "%LocalAppData%\Programs\Python\Python312\python.exe" (
    set "PY=%LocalAppData%\Programs\Python\Python312\python.exe"
)
if not defined PY goto install_failed

:launch
if /i "%~1"=="--check" (
    echo [check] Using %PY%
    exit /b 0
)
"%PY%" run_editor.py
if errorlevel 1 (
    echo.
    echo The editor exited with an error.
    pause
)
exit /b %errorlevel%

:install_failed
echo.
echo Could not install Python automatically.
echo Install Python 3.11 or newer from https://www.python.org/downloads/
echo (tick "Add python.exe to PATH"), then run this file again.
pause
exit /b 1

:find_python
rem Accept only a real Python 3.11+; the Microsoft Store "python" stub fails this test.
for %%C in (python py) do (
    if not defined PY (
        %%C -c "import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 11) else 1)" >nul 2>nul
        if not errorlevel 1 set "PY=%%C"
    )
)
exit /b 0
