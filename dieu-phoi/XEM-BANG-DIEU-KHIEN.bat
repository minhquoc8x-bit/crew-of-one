@echo off
chcp 65001 >nul
rem XEM-BANG-DIEU-KHIEN.bat — chay script sinh bang roi mo trang HTML (offline)
set "SCRIPT=%~dp0bang-dieu-khien\sinh_bang.py"
py -B "%SCRIPT%"
if errorlevel 1 (
  echo.
  echo [LOI] Script sinh bang khong chay duoc. Doc dong LOI phia tren.
  pause
  exit /b 1
)
start "" "%~dp0BANG-DIEU-KHIEN.html"
