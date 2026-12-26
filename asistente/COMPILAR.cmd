@echo off
cd /d "%~dp0"
"%SystemRoot%\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /target:winexe /platform:x64 /optimize+ /warnaserror+ /r:System.Windows.Forms.dll /r:System.Drawing.dll /out:Preparar_ISO_Episode_III.exe /win32icon:Aplicacion.ico /resource:Fondo.jpg,Fondo.jpg Motor.cs Discos.cs Arte.cs Ventana.cs
exit /b %errorlevel%
