@echo off
rem Banners of the Caliphate for the original Medieval II: Total War (Steam must be running)
cd /d "%~dp0"
if not exist "medieval2.exe" (
  echo Put this file and the "mods" folder in your Medieval II Total War folder,
  echo next to medieval2.exe, then run it again.
  pause
  exit /b 1
)
rem Fill in the unmodified game files the mod needs from your own copy of the game.
rem Existing files are never overwritten.
set "M=mods\banners_of_the_caliphate\data"
robocopy "data\sounds" "%M%\sounds" events.dat events.idx /XC /XN /XO /R:1 /W:1 >nul
robocopy "data\world\maps\base" "%M%\world\maps\base" /XF map.rwm /XC /XN /XO /R:1 /W:1 >nul
robocopy "data\world\maps\campaign\imperial_campaign" "%M%\world\maps\campaign\imperial_campaign" /XF *.psd *.rwm /XC /XN /XO /R:1 /W:1 >nul
if "%~1"=="setup" exit /b 0
set SteamAppId=4700
set SteamGameId=4700
start "" "%~dp0medieval2.exe" @mods\banners_of_the_caliphate\banners_of_the_caliphate.cfg
