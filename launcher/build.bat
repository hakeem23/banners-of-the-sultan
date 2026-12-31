@echo off
rem Builds "Banners of the Sultan.exe" with the C# compiler that comes with Windows.
cd /d "%~dp0"
"%WINDIR%\Microsoft.NET\Framework\v4.0.30319\csc.exe" /nologo /target:winexe /optimize+ /win32icon:launcher.ico /out:"..\Banners of the Sultan.exe" Launcher.cs
