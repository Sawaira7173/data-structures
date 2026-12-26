@echo off
REM Courier Parcel Tracking - stop backend (port 8000) and frontend (port 5173)
for /f "tokens=5" %%p in ('netstat -ano ^| findstr ":8000" ^| findstr LISTENING') do taskkill /PID %%p /F >nul 2>nul
for /f "tokens=5" %%p in ('netstat -ano ^| findstr ":5173" ^| findstr LISTENING') do taskkill /PID %%p /F >nul 2>nul
echo Courier Parcel Tracking services stopped.
pause
