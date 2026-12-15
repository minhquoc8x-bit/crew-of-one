@echo off
chcp 65001 >nul
rem MO.bat - mo phien Claude Code o GOC khung (phien Dieu phoi). Khung 1.2b, 23/11/2026 - BH8 24/11: thieu py => dung. BH15 27/11: do may, bao thieu.
rem   Bam dup file nay, hoac:  MO.bat              (phien Dieu phoi)
rem                            MO.bat --chrome     (them Claude in Chrome - tuy chon)
rem                            MO.bat --tho        (phien AI Agent chuyen mon rieng - vong 4)
rem                            MO.bat <tham so claude bat ky>
rem   Moi file tam cua phien (TEMP, npm, pip) ghi vao <goc>\_tam\  - khong rai vao C:\
rem   Goc = thu muc chua file nay (%~dp0) - khong cung o dia.
setlocal
set "GOC=%~dp0"
if "%GOC:~-1%"=="\" set "GOC=%GOC:~0,-1%"
set "TAM=%GOC%\_tam"
for %%D in (temp npm-cache pip-cache) do if not exist "%TAM%\%%D" mkdir "%TAM%\%%D"
set "TEMP=%TAM%\temp"
set "TMP=%TAM%\temp"
set "npm_config_cache=%TAM%\npm-cache"
set "PIP_CACHE_DIR=%TAM%\pip-cache"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
where claude >nul 2>nul
if errorlevel 1 (
  echo [LỖI] Chưa cài Claude Code - lệnh "claude" không có trên máy.
  echo       Cài theo hướng dẫn: https://code.claude.com/docs  rồi bấm lại MO.bat
  pause
  exit /b 1
)
where py >nul 2>nul
if errorlevel 1 (
  echo [LỖI] Không thấy lệnh "py" ^(Python cho Windows^).
  echo       Hook chặn của khung đóng cửa khi không chạy được: thiếu "py" thì MỌI công cụ của Claude Code bị chặn.
  echo       Python bản Microsoft Store KHÔNG có "py". Cài Python từ https://www.python.org/downloads/ ^(tick "py launcher"^) rồi bấm lại MO.bat
  pause
  exit /b 1
)
rem BH15: do may (Node, ffmpeg, GPU, o dia...) - thieu thi bao MOT lan kem lenh cai, KHONG tu cai, KHONG dung. Goi mien phi khong co may nay.
if exist "%GOC%\cong-cu\phu-thuoc\yeu_cau_may.py" py -B "%GOC%\cong-cu\phu-thuoc\yeu_cau_may.py" --mo
rem Vong 7 kenh 2: kiem nhanh cho dat thu muc + hook chan (chi in khi co loi chan, im khi on). Day du: bam KIEM-MAY.bat
if exist "%GOC%\cong-cu\cai-dat\kiem_may.py" py -B "%GOC%\cong-cu\cai-dat\kiem_may.py" --mo
rem Vong 4 (13/12/2026): MO.bat --tho = phien tho rieng. Claude Code chay voi --agent tho va bien MNMD_VAI=tho
rem   => guardrail chan_loi_khai biet day la AI Agent chuyen mon (luat mot cay but: khong ghi so, khong sua brief).
if /i "%~1"=="--tho" (
  set "MNMD_VAI=tho"
  cd /d "%GOC%"
  claude --agent tho
  endlocal
  exit /b
)
cd /d "%GOC%"
claude %*
endlocal
