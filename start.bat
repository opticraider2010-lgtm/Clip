@echo off
cd /d "%~dp0"
echo Setting up Clip Vyrex (the first time takes a few minutes)...
python -m pip install -q -r requirements.txt || goto fail
python app.py
:fail
echo.
echo Something went wrong. Is Python 3.11+ installed from python.org with "Add to PATH" ticked?
pause
