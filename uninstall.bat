@echo off
setlocal
py -3 -B -X utf8 "%~dp0scripts\setup.py" uninstall
set "setup_status=%errorlevel%"
pause
exit /b %setup_status%
