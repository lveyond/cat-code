@echo off
chcp 65001 >nul 2>&1
echo ============================================================
echo 代码猫 - 简单打包（推荐）
echo ============================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found, please install Python 3.11+
    pause
    exit /b 1
)

echo [OK] Python detected
python --version
echo.

REM Ask about virtual environment
echo Note: Using virtual environment can avoid affecting other Python projects
echo.
set /p USE_VENV="Use virtual environment? (Y/n, recommended Y): "
if /i "%USE_VENV%"=="n" (
    echo Skipping virtual environment, using current Python environment
    goto :skip_venv
)

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Virtual environment creation failed, using current Python environment
        goto :skip_venv
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment found
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [WARNING] Virtual environment activation failed, using current Python environment
    goto :skip_venv
)
echo [OK] Virtual environment activated
echo.

:skip_venv

REM Check and install dependencies
echo Checking dependencies...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo Installing project dependencies...
    python -m pip install -r requirements-minimal.txt
    if errorlevel 1 (
        echo [ERROR] Dependency installation failed
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed
)

REM Check PyInstaller
python -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
    if errorlevel 1 (
        echo [ERROR] Failed to install PyInstaller
        pause
        exit /b 1
    )
    echo [OK] PyInstaller installed
) else (
    echo [OK] PyInstaller detected
)

echo.
echo Starting build process...
echo This may take a few minutes, please wait...
echo.

python build_exe_simple.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed, please check error messages above
    pause
    exit /b 1
)

echo.
if "%USE_VENV%"=="" (
    echo Note: This build used virtual environment, will not affect other Python projects
    echo    Virtual environment location: venv\ folder (can be deleted after build)
)
echo.
pause
