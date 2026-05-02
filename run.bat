@echo off
setlocal enabledelayedexpansion

if not exist "out\projet\NSGAII_WFG_Runner.class" (
    echo ✗ Not compiled yet. Run build.bat first.
    pause
    exit /b 1
)

echo.
echo ╔══════════════════════════════════════════════════════╗
echo ║ Running NSGA-II WFG Benchmark                       ║
echo ╚══════════════════════════════════════════════════════╝
echo.

java -cp "out" projet.NSGAII_WFG_Runner
