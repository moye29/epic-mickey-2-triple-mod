@echo off
chcp 65001 >nul
echo Epic Mickey 2 三合一补丁安装器
echo 需要 Python 3（Deck 自带；Windows 没有的话去 python.org 装一个，安装时勾 Add to PATH）
echo.
set /p GAME=把游戏文件夹拖到这个窗口里再回车（就是有 DEM2.exe 的那个文件夹）：
set GAME=%GAME:"=%
python "%~dp0install.py" "%GAME%"
pause
