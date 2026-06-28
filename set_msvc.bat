@echo off
set "COMPILER_DIR=D:\sw_to_install\MSVC"

:: Append to PATH
set "PATH=%COMPILER_DIR%\VC\Tools\MSVC\14.50.35717\bin\Hostx64\x64;%COMPILER_DIR%\Windows Kits\10\bin\10.0.26100.0\x64;%COMPILER_DIR%\Windows Kits\10\bin\10.0.26100.0\x64\ucrt;%PATH%"

:: Set INCLUDE
set "INCLUDE=%COMPILER_DIR%\VC\Tools\MSVC\14.50.35717\include;%COMPILER_DIR%\Windows Kits\10\Include\10.0.26100.0\ucrt;%COMPILER_DIR%\Windows Kits\10\Include\10.0.26100.0\shared;%COMPILER_DIR%\Windows Kits\10\Include\10.0.26100.0\um;%COMPILER_DIR%\Windows Kits\10\Include\10.0.26100.0\winrt;%COMPILER_DIR%\Windows Kits\10\Include\10.0.26100.0\cppwinrt"

:: Set LIB
set "LIB=%COMPILER_DIR%\VC\Tools\MSVC\14.50.35717\lib\x64;%COMPILER_DIR%\Windows Kits\10\Lib\10.0.26100.0\ucrt\x64;%COMPILER_DIR%\Windows Kits\10\Lib\10.0.26100.0\um\x64"

:: Set SDK flags
set "DISTUTILS_USE_SDK=1"
set "MSSDK=1"

echo Portable C++ Compiler Armed. Ready for Unsloth.