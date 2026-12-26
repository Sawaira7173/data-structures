@echo off
title Courier Parcel Tracking
cd /d %~dp0
echo %~dp0 | findstr /I "\\Temp\\Rar" >nul
if not errorlevel 1 (
  echo.
  echo ERROR: Tum ZIP ke andar se chala rahe ho. Pehle ZIP extract karo.
  echo ZIP par right-click ^> Extract All karo, phir extract hue Courier-Parcel-Tracking folder ke andar se run.bat chalao.
  echo.
  pause
  exit /b 1
)
setlocal EnableDelayedExpansion

REM ============================================================
REM Courier Parcel Tracking - one click run
REM First run : installs Python + Node.js (if missing, via winget),
REM             Python environment, Python packages, Node files.
REM Next runs : no install, direct Chrome opens.
REM ============================================================

REM ---- Python check / auto install ----
where python >nul 2>nul
if errorlevel 1 (
  echo Python install nahi hai. Pehli bar auto install ho raha hai, internet on rakho...
  where winget >nul 2>nul
  if errorlevel 1 (
    echo winget nahi mila. Python yahan se install karo, "Add Python to PATH" tick karna:
    start https://www.python.org/downloads/
    pause
    exit /b 1
  )
  winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
  set "PATH=%PATH%;%LOCALAPPDATA%\Programs\Python\Python312\;%LOCALAPPDATA%\Programs\Python\Python312\Scripts\;C:\Program Files\Python312\;C:\Program Files\Python312\Scripts\"
)
where python >nul 2>nul
if errorlevel 1 (
  echo Python install ho gaya hai, bas is window ko band karke run.bat dobara chalao.
  pause
  exit /b 0
)

REM ---- Node.js check / auto install ----
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js install nahi hai. Pehli bar auto install ho raha hai, internet on rakho...
  where winget >nul 2>nul
  if errorlevel 1 (
    echo winget nahi mila. Node.js yahan se install karo:
    start https://nodejs.org/
    pause
    exit /b 1
  )
  winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements
  set "PATH=%PATH%;C:\Program Files\nodejs\"
)
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js install ho gaya hai, bas is window ko band karke run.bat dobara chalao.
  pause
  exit /b 0
)
where npm >nul 2>nul
if errorlevel 1 set "PATH=%PATH%;C:\Program Files\nodejs\"

REM ---- First run only: Python environment + packages ----
if not exist backend\.venv\Scripts\python.exe (
  echo First run: Python environment ban raha hai...
  python -m venv backend\.venv
  call backend\.venv\Scripts\activate.bat
  echo First run: Python packages install ho rahe hain...
  python -m pip install -r requirements.txt
) else (
  call backend\.venv\Scripts\activate.bat
  python -c "import fastapi, uvicorn" >nul 2>nul || python -m pip install -r requirements.txt
)

REM ---- First run only: Node files ----
if not exist frontend\node_modules (
  echo First run: Node files install ho rahi hain...
  pushd frontend
  call npm install
  popd
)

echo Installation complete. Ab run.bat chalao.
pause
exit /b 0
REM ---- start wala hissa install.bat mein nahi chalega ----
echo Courier Parcel Tracking start ho raha hai...
start "Courier Parcel Tracking Backend" cmd /k "cd /d %~dp0backend && call .venv\Scripts\activate.bat && uvicorn main:app --host 127.0.0.1 --port 8000"
start "Courier Parcel Tracking Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

timeout /t 4 /nobreak >nul
start chrome http://localhost:5173 2>nul || start http://localhost:5173

echo Ho gaya: http://localhost:5173
echo Band karne ke liye Backend + Frontend windows band karo, ya stop.bat chalao.
timeout /t 2 /nobreak >nul
exit /b 0
