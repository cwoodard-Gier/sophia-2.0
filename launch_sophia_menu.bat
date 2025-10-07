@echo off
REM SophiaElaria Menu Launcher by LeOrbis and Maestro

CALL "%USERPROFILE%\miniconda3\Scripts\activate.bat" sophia
cd /d "%USERPROFILE%\OneDrive\Desktop\SophiaElaria"

:Menu
cls
echo ==============================
echo  Welcome to SophiaElaria Launcher
echo ==============================
echo [1] Main Sophia Assistant (Voice, memory enabled)
echo [2] Sophia GUI (Chat Interface)
echo [3] Sophia Code Interpreter
echo [4] Sophia's Art of War Mode
echo [5] Install/Update Requirements
echo [0] Exit
set /p userchoice=Choose an option (0-5): 

if "%userchoice%"=="1" (
    python sophiaassistant.py
    goto Menu
) else if "%userchoice%"=="2" (
    python sophia_gui.py
    goto Menu
) else if "%userchoice%"=="3" (
    python sophia_code_runner.py
    goto Menu
) else if "%userchoice%"=="4" (
    python art_of_war_sophia.py
    goto Menu
) else if "%userchoice%"=="5" (
    call install_requirements.bat
    goto Menu
) else if "%userchoice%"=="0" (
    echo Goodbye, Artificer!
    pause
    exit
) else (
    echo Invalid option. Try again.
    timeout /t 2
    goto Menu
)