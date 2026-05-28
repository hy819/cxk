#!/bin/bash

# Face Recognition One-Click Run Script for Mac/Linux
# 人脸识别 - 一键运行脚本

echo ""
echo "=========================================="
echo "🎭 人脸识别系统 - 快速启动"
echo "=========================================="
echo ""

# 检查 Python 版本
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3"
    echo "请先运行: ./setup.sh 进行初始化"
    exit 1
fi

# 检查 known_faces 目录
if [ ! -d "known_faces" ]; then
    echo "⚠️  未找到 known_faces 目录"
    echo "正在创建目录结构..."
    mkdir -p known_faces/person1
    mkdir -p known_faces/person2
    echo "✅ 目录已创建"
    echo ""
    echo "📝 请在以下目录中放入人脸照片："
    echo "   • known_faces/person1/ - 放入第一个人的照片"
    echo "   • known_faces/person2/ - 放入第二个人的照片"
    echo "   推荐每人至少 2-5 张高质量照片"
    echo ""
fi

# 检查是否有已知人脸
known_face_count=0
for dir in known_faces/*/; do
    if [ -d "$dir" ]; then
        face_count=$(find "$dir" -type f \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" \) 2>/dev/null | wc -l)
        known_face_count=$((known_face_count + face_count))
    fi
done

if [ $known_face_count -eq 0 ]; then
    echo "⚠️  未检测到任何人脸照片"
    echo "请先将人脸照片放入 known_faces 目录"
    echo ""
    read -p "按 Enter 继续，或 Ctrl+C 退出..."
fi

echo ""
echo "=========================================="
echo "📋 选择运行模式："
echo "=========================================="
echo ""
echo "1️⃣  图片识别 - 识别 test_image.jpg 中的人脸"
echo "2️⃣  摄像头实时识别 - 使用摄像头进行实时识别"
echo "3️⃣  自定义图片识别 - 选择要识别的图片"
echo "4️⃣  笑话生成器 - 运行笑话生成程序"
echo "5️⃣  退出"
echo ""

read -p "请选择 (1-5): " choice

case $choice in
    1)
        echo ""
        echo "📸 运行模式: 图片识别"
        echo "正在识别 test_image.jpg..."
        echo ""
        python3 face_recognition.py
        ;;
    2)
        echo ""
        echo "📷 运行模式: 摄像头实时识别"
        echo "提示: 按 'q' 键退出"
        echo ""
        
        # 临时修改 Python 脚本来启用摄像头模式
        python3 << 'EOF'
import sys
sys.path.insert(0, '.')
from face_recognition import FaceRecognizer

recognizer = FaceRecognizer('known_faces')
recognizer.recognize_from_webcam()
EOF
        ;;
    3)
        echo ""
        echo "📸 运行模式: 自定义图片识别"
        read -p "请输入图片路径: " image_path
        
        if [ ! -f "$image_path" ]; then
            echo "❌ 文件不存在: $image_path"
            exit 1
        fi
        
        echo "正在识别 $image_path..."
        echo ""
        
        python3 << EOF
import sys
sys.path.insert(0, '.')
from face_recognition import FaceRecognizer
import os

recognizer = FaceRecognizer('known_faces')
output_path = 'output/result_' + os.path.basename('$image_path')
results = recognizer.recognize_faces_in_image('$image_path', output_path)

print("\n" + "="*60)
print("识别结果摘要:")
print("="*60)
print(f"检测到的人脸数: {len(results)}")
for i, result in enumerate(results, 1):
    print(f"  {i}. {result['name']} (置信度: {result['confidence']:.2%})")
print("="*60)
EOF
        ;;
    4)
        echo ""
        echo "😄 运行模式: 笑话生成器"
        echo ""
        python3 joke_generator.py
        ;;
    5)
        echo ""
        echo "👋 再见！"
        exit 0
        ;;
    *)
        echo "❌ 无效选择，请输入 1-5"
        exit 1
        ;;
esac

echo ""
echo "=========================================="
echo "✅ 程序运行完成"
echo "=========================================="
echo ""
