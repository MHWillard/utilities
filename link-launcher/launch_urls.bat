@echo off
REM Launch URLs in Chrome using environment variables from .env file
REM The .env file should be in the same directory as this script

REM Run the Python script
REM Environment variables are now read from .env file by the Python script
python "%~dp0launch_urls.py"
