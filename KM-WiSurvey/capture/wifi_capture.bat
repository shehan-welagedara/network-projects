@echo off
REM KM-WiSurvey capture script - Shehan Welagedara, CT6052ES
REM Saves one netsh scan per survey point into .\Survey\<POINT>.txt
set "OUT=%~dp0Survey"
if not exist "%OUT%" mkdir "%OUT%"
echo KM-WiSurvey capture - saving to %OUT%
echo Name each point FLOOR-CELL, e.g. L1-H6, L8-F3. Type Q to quit.
:loop
set "P="
set /p P=Point name: 
if "%P%"=="" goto loop
if /i "%P%"=="Q" exit /b
(echo POINT %P% & echo TIME %date% %time% & netsh wlan show networks mode=bssid) > "%OUT%\%P%.txt"
for %%A in ("%OUT%\%P%.txt") do echo Saved %%~fA (%%~zA bytes)
goto loop
