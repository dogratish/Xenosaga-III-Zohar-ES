@echo off
setlocal
pushd "%~dp0" || exit /b 1
py -3 -I -B -S -c "import sys,tkinter;sys.exit(0 if sys.version_info >= (3,10) and sys.maxsize > 2**32 else 1)" >nul 2>&1
if not errorlevel 1 (
  py -3 -I -B -S interno\comprobar.py
  goto fin
)
for %%V in (314 313 312 311 310) do (
  if exist "%LOCALAPPDATA%\Programs\Python\Python%%V\python.exe" (
    "%LOCALAPPDATA%\Programs\Python\Python%%V\python.exe" -I -B -S -c "import sys,tkinter;sys.exit(0 if sys.maxsize > 2**32 else 1)" >nul 2>&1
    if not errorlevel 1 (
      "%LOCALAPPDATA%\Programs\Python\Python%%V\python.exe" -I -B -S interno\comprobar.py
      goto fin
    )
  )
)
python -I -B -S -c "import sys,tkinter;sys.exit(0 if sys.version_info >= (3,10) and sys.maxsize > 2**32 else 1)" >nul 2>&1
if not errorlevel 1 (
  python -I -B -S interno\comprobar.py
  goto fin
)
echo Se necesita Python 3.10 o posterior de 64 bits con Tcl/Tk.
popd
pause
exit /b 1
:fin
set "RC=%errorlevel%"
popd
pause
exit /b %RC%
