@echo off
setlocal enabledelayedexpansion

echo.
echo ╔══════════════════════════════════════════════════════╗
echo ║ Building NSGA-II WFG Runner (jmetal 4.5.2)          ║
echo ╚══════════════════════════════════════════════════════╝
echo.

REM Compile jmetal framework (only if not already compiled)
if not exist "out\jmetal\core\Algorithm.class" (
    echo [1/2] Compiling jmetal 4.5.2 framework...
    javac -d out @sources.txt
    if errorlevel 1 (
        echo ✗ Failed to compile jmetal framework
        exit /b 1
    )
    echo ✓ jmetal framework compiled
)

REM Compile project
echo [2/2] Compiling NSGAII_WFG_Runner...
javac -cp "out" -d out src/projet/NSGAII_WFG_Runner.java
if errorlevel 1 (
    echo ✗ Compilation failed
    exit /b 1
)
echo ✓ Project compiled

echo.
echo ╔══════════════════════════════════════════════════════╗
echo ║ ✅ Build successful!                                ║
echo ║ To run: java -cp "out" projet.NSGAII_WFG_Runner    ║
echo ╚══════════════════════════════════════════════════════╝
echo.
