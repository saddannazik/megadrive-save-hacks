@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=
py -3 --version >nul 2>&1 && set PY=py -3
if not defined PY python --version >nul 2>&1 && set PY=python
if not defined PY for /d %%D in ("%LocalAppData%\Programs\Python\Python3*") do if exist "%%~D\python.exe" set PY="%%~D\python.exe"
if not defined PY (
  echo Nao encontrei o Python neste computador.
  echo Instale em python.org/downloads e marque "Add python.exe to PATH".
  pause
  exit /b 1
)
echo Python encontrado: %PY%
echo.
echo Instalando o PyInstaller (precisa de internet)...
%PY% -m pip install --upgrade pyinstaller
if errorlevel 1 (
  echo.
  echo Nao consegui instalar o PyInstaller.
  pause
  exit /b 1
)
echo.
echo Gerando o .exe...
%PY% -m PyInstaller --noconfirm --onefile --windowed --icon icone.ico --name "Aplicador de IPS" aplicador_ips.py
if errorlevel 1 (
  echo.
  echo Deu erro ao gerar o .exe.
  pause
  exit /b 1
)
echo.
echo Pronto! O arquivo esta em: dist\Aplicador de IPS.exe
pause
