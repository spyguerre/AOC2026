
@echo off
setlocal EnableDelayedExpansion

REM Try to extract day from argument
set "day=%~1"

REM Default to current day if no argument was provided
if "%day%"=="" (
    for /f %%a in ('powershell -NoProfile -Command "(Get-Date).Day"') do set "day=%%a"
)

REM Define other constants and variables
set "year=2026"

REM Read session token
set /p token=<AoC_token.txt

REM Format directory name with leading zero
set "dir=day0%day%"
if %day% GEQ 10 set "dir=day%day%"

REM Create directory
if not exist "%dir%" mkdir "%dir%"

REM Copy and create files
copy /Y "template.py" "%dir%\silver.py" >nul
type nul > "%dir%\gold.py"
copy /Y "template.md" "%dir%\comments.md" >nul

REM Fetch and save input
curl -s -b "session=%token%" "https://adventofcode.com/%year%/day/%day%/input" -o "%dir%\input.txt"

REM Fetch, extract and save test input
powershell -NoProfile -Command ^
    "$html = (Invoke-WebRequest -UseBasicParsing 'https://adventofcode.com/%year%/day/%day%' -Headers @{Cookie='session=%token%'}).Content; " ^
    "$blocks = [regex]::Matches($html, '(?s)<code>(.*?)</code>'); " ^
    "$longest = ''; " ^
    "foreach ($block in $blocks) { $text = [System.Net.WebUtility]::HtmlDecode($block.Groups[1].Value); if ($text.Length -gt $longest.Length) { $longest = $text } }; " ^
    "$longest = $longest.TrimEnd([char]10, [char]13); " ^
    "[System.IO.File]::WriteAllText('%dir%\test_input.txt', $longest)"

REM Edit day number in Python script
powershell -NoProfile -Command ^
    "(Get-Content '%dir%\silver.py' -Raw).Replace('""InsertDayNumberHere""', '%day%') | Set-Content '%dir%\silver.py' -NoNewline"

REM Activate Python virtual environment
call .venv\Scripts\activate.bat

endlocal
