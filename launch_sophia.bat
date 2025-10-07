@echo off
REM One-click launcher for Sophia Elaria AI Assistant

REM Activate conda environment (make sure path matches your install)
CALL "%USERPROFILE%\miniconda3\Scripts\activate.bat" sophia

REM Change to project folder
cd /d "%USERPROFILE%\OneDrive\Desktop\SophiaElaria"

REM Run Sophia! (add -u for unbuffered output if issues arise)
python sophiaassistant.py

REM Keep window open for review/errors
echo.
echo Sophia session ended. Press any key to exit...
pause >nul