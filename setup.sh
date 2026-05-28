#!/bin/bash

# Face Recognition Setup Script for Mac/Linux
# 自动安装依赖和创建目录

echo "=========================================="
echo "🎭 人脸识别系统 - 自动安装脚本"
echo "=========================================="
echo ""

# 检查 Python 版本
echo "📋 检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python 3.7+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ 已找到 Python $PYTHON_VERSION"
echo ""

# 检查 pip
echo "📋 检查 pip..."
if ! command -v pip3 &> /dev/null; then
    echo "❌ 未找到 pip3，请先安装"
    exit 1
fi
echo "✅ pip 已安装"
echo ""

# 检查系统依赖 (Mac)
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "🍎 检测到 macOS 系统"
    echo "📋 检查 Xcode Command Line Tools..."
    
    if ! xcode-select -p &> /dev/null; then
        echo "⚠️  需要安装 Xcode Command Line Tools"
        echo "正在安装..."
        xcode-select --install
        echo "请等待安装完成后重新运行此脚本"
        exit 1
    fi
    echo "✅ Xcode Command Line Tools 已安装"
    
    echo "📋 检查 CMake..."
    if ! command -v cmake &> /dev/null; then
        echo "⚠️  需要安装 CMake"
        echo "正在使用 Homebrew 安装..."
        if ! command -v brew &> /dev/null; then
            echo "❌ 未找到 Homebrew，请先安装: https://brew.sh"
            exit 1
        fi
        brew install cmake
    fi
    echo "✅ CMake 已安装"
fi

# 检查系统依赖 (Linux)
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "🐧 检测到 Linux 系统"
    echo "📋 检查编译工具..."
    
    if ! command -v cmake &> /dev/null; then
        echo "⚠️  需要安装 build-essential 和 cmake"
        echo "正在安装..."
        sudo apt-get update
        sudo apt-get install -y build-essential cmake
    fi
    echo "✅ 编译工具已安装"
fi

echo ""
echo "📦 安装 Python 依赖包..."
echo "这可能需要 5-15 分钟，请耐心等待..."
echo ""

pip3 install --upgrade pip setuptools wheel
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ 依赖安装失败"
    exit 1
fi

echo ""
echo "✅ 依赖包安装完成"
echo ""

# 创建目录结构
echo "📁 创建项目目录结构..."

mkdir -p known_faces
echo "✅ 创建 known_faces/ 目录"

mkdir -p known_faces/person1
echo "✅ 创建 known_faces/person1/ 目录"

mkdir -p known_faces/person2
echo "✅ 创建 known_faces/person2/ 目录"

mkdir -p output
echo "✅ 创建 output/ 目录"

echo ""
echo "=========================================="
echo "✨ 安装完成！"
echo "=========================================="
echo ""
echo "📝 下一步操作："
echo ""
echo "1️⃣  添加已知人脸图片："
echo "   • 将人脸照片放入 known_faces/person1/"
echo "   • 将人脸照片放入 known_faces/person2/"
echo "   • 推荐每人至少 2-5 张高质量照片"
echo ""
echo "2️⃣  运行人脸识别程序："
echo "   python3 face_recognition.py"
echo ""
echo "3️⃣  或使用摄像头实时识别："
echo "   编辑 face_recognition.py 文件"
echo "   取消注释最后的 recognizer.recognize_from_webcam() 行"
echo ""
echo "4️⃣  运行笑话生成器（可选）："
echo "   python3 joke_generator.py"
echo ""
echo "=========================================="
echo "✅ 所有依赖已安装，祝你使用愉快！🎉"
echo "=========================================="
