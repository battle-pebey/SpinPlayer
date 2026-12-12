@echo off
pip install -r requirements.txt
pyinstaller --onefile --noconsole --name SpinPlayer --add-data "assets;assets" main.py
echo Done: dist\SpinPlayer.exe
pause
