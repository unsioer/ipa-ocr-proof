@echo off
setlocal
chcp 65001 >nul
pushd "%~dp0.."
"D:\Users\unsio\miniconda3\python.exe" -X utf8 scripts\build_proof_corpus.py
if errorlevel 1 goto failed
"D:\Users\unsio\miniconda3\python.exe" -X utf8 scripts\serve_proof.py --open-browser
popd
endlocal
exit /b
:failed
echo Import failed. See the error above. The server was not started.
pause
popd
endlocal
exit /b 1
