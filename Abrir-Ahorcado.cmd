@echo off
setlocal
title Juego del Ahorcado - Paso 2
pushd "%~dp0" || goto archivos
if not exist "main.py" goto sin_main

py.exe -3 --version >nul 2>&1
if not errorlevel 1 goto con_py
python.exe --version >nul 2>&1
if errorlevel 1 goto sin_python

python.exe -B main.py
goto terminar

:con_py
py.exe -3 -B main.py
goto terminar

:sin_main
echo No se encontro main.py junto a este archivo.
goto error

:sin_python
echo No se encontro Python 3. Instala Python 3 para abrir el juego.
goto error

:archivos
echo No se pudo abrir la carpeta del juego.
pause
exit /b 1

:error
popd
pause
exit /b 1

:terminar
set "resultado=%errorlevel%"
popd
if not "%resultado%"=="0" echo El programa termino con un error. Revisa el mensaje anterior.
pause
exit /b %resultado%
