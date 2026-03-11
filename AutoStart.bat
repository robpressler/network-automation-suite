@echo off
:menu
cls
title Network Automation Suite
echo ======================================================
echo           NETWORK BACKUP SELECTION MENU
echo ======================================================
echo.
echo  1) High-Speed Direct Access
echo     [Fastest: Uses 1 known credential for all devices]
echo.
echo  2) Aggressive Credential Discovery 
echo     [Efficient: Cycles password list; possible lockout risk]
echo.
echo  3) Rate-Limited Secure Cycle
echo     [Safest: Throttled to bypass security/CoPP thresholds]
echo.
echo  4) Exit
echo.
echo ======================================================
set /p choice="Select Execution Profile (1-4): "

if "%choice%"=="1" goto manual_creds
if "%choice%"=="2" goto auto_cycle
if "%choice%"=="3" goto throttled_cycle
if "%choice%"=="4" exit

:: Prevents accidental fall-through
goto menu

:manual_creds
echo.
echo --- Manual Credential Entry ---
set /p u_name="Username: "
set /p u_pass="Password: "
set /p w_count="Worker Threads: "
python main.py 1 %w_count% %u_name% %u_pass%
pause
goto menu

:auto_cycle
echo.
echo --- Automatic Credential Cycling ---
set /p w_count="Worker Threads: "
python main.py 2 %w_count%
pause
goto menu

:throttled_cycle
echo.
echo --- Secure Rate-Limited Cycling ---
set /p w_count="Worker Threads: "
set /p c_down="Cooldown Delay (Seconds): "
python main.py 3 %w_count% %c_down%
pause
goto menu