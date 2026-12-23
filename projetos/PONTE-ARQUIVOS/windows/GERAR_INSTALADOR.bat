@echo off
rem Gera instaladores\PONTE-Arquivos-Publico-Setup.exe. Precisa de Python 3.12+ e Inno Setup 6.
rem Tudo que e temporario fica em TRABALHO (padrao no disco E:), nada no C:.
setlocal
cd /d "%~dp0"
if not defined TRABALHO set "TRABALHO=E:\ponte-publico-build"
if not exist "%TRABALHO%\tmp" mkdir "%TRABALHO%\tmp" || exit /b 1
set "TEMP=%TRABALHO%\tmp"
set "TMP=%TRABALHO%\tmp"
set "PIP_CACHE_DIR=%TRABALHO%\pip"
set "PYINSTALLER_CONFIG_DIR=%TRABALHO%\pyi"
set "PONTE_TEST_ROOT=%TRABALHO%\tmp"
set "PYTHONDONTWRITEBYTECODE=1"
if not exist "%TRABALHO%\venv\Scripts\python.exe" python -m venv "%TRABALHO%\venv" || exit /b 1
set "PY=%TRABALHO%\venv\Scripts\python.exe"
"%PY%" -m pip install -q cryptography==46.0.5 segno==1.6.6 pyinstaller==6.22.3 || exit /b 1
"%PY%" -B ..\desktop\test_receiver.py || exit /b 1
"%PY%" -m PyInstaller --noconfirm --clean --onedir --windowed --noupx --icon "%~dp0ponte.ico" --name PONTE-Arquivos-Publico --distpath "%TRABALHO%\dist" --workpath "%TRABALHO%\work" --specpath "%TRABALHO%" ..\desktop\gui.py || exit /b 1
set "ISCC="
for %%I in ("%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 6\ISCC.exe" "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe") do if exist %%I set "ISCC=%%~I"
if not defined ISCC echo Inno Setup 6 nao encontrado.& exit /b 1
"%ISCC%" /Qp "/DPayload=%TRABALHO%\dist\PONTE-Arquivos-Publico" "/DSaida=%~dp0..\instaladores" ponte.iss || exit /b 1
echo PRONTO: instaladores\PONTE-Arquivos-Publico-Setup.exe
