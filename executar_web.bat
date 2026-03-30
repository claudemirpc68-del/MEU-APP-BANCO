@echo off
title MINI CAIXA ATM - Web Server
echo.
echo ========================================
echo    MINI CAIXA - Backend API
echo ========================================
echo.
echo Instalando dependencias...
pip install flask flask-cors
echo.
echo Iniciando servidor em http://localhost:5000
echo Abrindo navegador...
start http://localhost:5000
python backend\app.py
pause
