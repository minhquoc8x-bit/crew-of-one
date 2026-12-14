@echo off
chcp 65001 >nul
rem KIEM-MAY.bat - kiem may MOT lan truoc khi dung (Duet B vong 7 kenh 2, 14/12/2026).
rem   Bam dup file nay. KHONG cai gi, KHONG sua gi (chi ghi _tam\kiem-may.txt). Moi cho hong kem cach sua + ma Lxx (xem LOI-HAY-GAP.md).
rem   Buoc cuoi (tuy chon, hoi truoc): nho Claude Code chay mot viec nho that - ton ~1 luot nho cua goi Claude.
setlocal
set "GOC=%~dp0"
if "%GOC:~-1%"=="\" set "GOC=%GOC:~0,-1%"
set "TAM=%GOC%\_tam"
if not exist "%TAM%\temp" mkdir "%TAM%\temp"
set "TEMP=%TAM%\temp"
set "TMP=%TAM%\temp"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
cd /d "%GOC%"
where py >nul 2>nul
if errorlevel 1 (
  echo [L04] Khong thay lenh "py" ^(Python cho Windows^). Thieu "py" thi hook cua khung chan MOI cong cu cua Claude Code.
  echo       Cach sua: cai Python tu https://www.python.org/downloads/ - o man hinh dau tick "py launcher" va "Add python.exe to PATH".
  echo       Hoac mo PowerShell, dan:  winget install -e --id Python.Python.3.12
  echo       Python ban Microsoft Store KHONG co "py". Cai xong: dong cua so nay, bam lai KIEM-MAY.bat
  pause
  exit /b 1
)
py -B "%GOC%\cong-cu\cai-dat\kiem_may.py" --chay-thu
if errorlevel 1 (
  echo.
  pause
  exit /b 1
)
echo.
echo Buoc cuoi ^(tuy chon^): nho Claude Code tu chay mot viec nho that, xem no co hoi quyen khong va ton bao nhieu token.
echo Ton khoang 1 luot nho cua goi Claude ^(model Haiku^). Go C roi Enter de thu - chi Enter de bo qua.
set "TRA="
set /p "TRA=> "
if /i "%TRA%"=="C" (
  echo Dang thu - mat khoang 10-60 giay...
  py -B "%GOC%\cong-cu\cai-dat\kiem_may.py" --chay-thu --claude
)
echo.
pause
endlocal
