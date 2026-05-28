@echo off
REM Face Recognition Setup Script for Windows
REM 自动安装依赖和创建目录

chcp 65001 >nul 2>&1
cls

echo ==========================================
echo 🎭 人脸识别系统 - 自动安装脚本 (Windows)
echo ==========================================
echo.

REM 检查 Python 版本
echo 📋 检查 Python 版本...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到 Python，请先安装 Python 3.7+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✅ 已找到 Python %PYTHON_VERSION%
echo.

REM 检查 pip
echo 📋 检查 pip...
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到 pip，请先安装
    pause
    exit /b 1
)
echo ✅ pip 已安装
echo.

REM 升级 pip
echo 📦 升级 pip...
python -m pip install --upgrade pip setuptools wheel

REM 检查 requirements.txt
echo.
echo 📋 检查 requirements.txt 文件...
if not exist "requirements.txt" (
    echo ❌ 未找到 requirements.txt 文件
    pause
    exit /b 1
)
echo ✅ requirements.txt 文件存在
echo.

REM 安装依赖
echo 📦 安装 Python 依赖包...
echo 这可能需要 5-15 分钟，请耐心等待...
echo.

python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ❌ 依赖安装失败
    echo 可能原因：
    echo 1. 网络连接问题
    echo 2. Python 版本过低 (需要 3.7+)
    echo 3. 缺少 Visual Studio Build Tools
    echo.
    echo 解决方案：
    echo 访问以下链接下载 Visual Studio Build Tools：
    echo https://visualstudio.microsoft.com/visual-cpp-build-tools/
    pause
    exit /b 1
)

echo.
echo ✅ 依赖包安装完成
echo.

REM 创建目录结构
echo 📁 创建项目目录结构...

if not exist "known_faces" (
    mkdir known_faces
    echo ✅ 创建 known_faces\ 目录
) else (
    echo ℹ️  known_faces\ 目录已存在
)

if not exist "known_faces\person1" (
    mkdir known_faces\person1
    echo ✅ 创建 known_faces\person1\ 目录
) else (
    echo ℹ️  known_faces\person1\ 目录已存在
)

if not exist "known_faces\person2" (
    mkdir known_faces\person2
    echo ✅ 创建 known_faces\person2\ 目录
) else (
    echo ℹ️  known_faces\person2\ 目录已存在
)

if not exist "output" (
    mkdir output
    echo ✅ 创建 output\ 目录
) else (
    echo ℹ️  output\ 目录已存在
)

echo.
echo ==========================================
echo ✨ 安装完成！
echo ==========================================
echo.
echo 📝 下一步操作：
echo.
echo 1️⃣  添加已知人脸图片：
echo    • 将人脸照片放入 known_faces\person1\
echo    • 将人脸照片放入 known_faces\person2\
echo    • 推荐每人至少 2-5 张高质量照片
echo.
echo 2️⃣  运行人脸识别程序：
echo    python face_recognition.py
echo.
echo 3️⃣  或使用摄像头实时识别：
echo    编辑 face_recognition.py 文件
echo    取消注释最后的 recognizer.recognize_from_webcam() 行
echo.
echo 4️⃣  运行笑话生成器（可选）：
echo    python joke_generator.py
echo.
echo ==========================================
echo ✅ 所有依赖已安装，祝你使用愉快！🎉
echo ==========================================
echo.
pause
