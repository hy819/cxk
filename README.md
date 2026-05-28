# 人脸识别项目

这是一个基于Python的人脸识别系统，可以进行图片人脸识别和实时摄像头识别。

## 功能特性

- ✅ 人脸检测和识别
- ✅ 支持图片识别
- ✅ 支持实时摄像头识别
- ✅ 高精度人脸匹配
- ✅ 识别结果可视化

## 安装要求

### 系统要求

- Python 3.7+
- CMake（用于编译dlib）
- 已安装pip包管理器

### 依赖安装

```bash
pip install -r requirements.txt
```

**注意**: 首次安装可能需要较长时间，因为需要编译dlib库。

#### 常见安装问题

**Windows用户**:
- 确保已安装Visual Studio Build Tools
- 如果dlib编译失败，可尝试下载预编译版本

**Mac用户**:
```bash
# 确保已安装Xcode Command Line Tools
xcode-select --install
```

**Linux用户**:
```bash
sudo apt-get install build-essential cmake
```

## 项目结构

```
.
├── face_recognition.py    # 主程序
├── requirements.txt       # 依赖配置
├── README.md             # 本文档
├── known_faces/          # 已知人脸数据库（自动创建）
│   ├── person1/          # 人物1的人脸图片
│   │   ├── img1.jpg
│   │   └── img2.jpg
│   └── person2/          # 人物2的人脸图片
│       └── img1.jpg
├── test_image.jpg        # 测试图片（可选）
└── output.jpg            # 识别结果输出（自动生成）
```

## 使用方法

### 1. 准备已知人脸数据

首先，创建一个包含已知人脸的目录结构：

```bash
mkdir -p known_faces/张三
mkdir -p known_faces/李四
```

然后将每个人的多张人脸照片放入对应目录。**推荐每人至少放2-5张不同角度、光线的照片。**

```
known_faces/
├── 张三/
│   ├── photo1.jpg
│   ├── photo2.jpg
│   └── photo3.jpg
└── 李四/
    ├── photo1.jpg
    └── photo2.jpg
```

### 2. 图片识别

```python
from face_recognition import FaceRecognizer

# 创建识别器
recognizer = FaceRecognizer('known_faces')

# 识别图片
results = recognizer.recognize_faces_in_image(
    'test_image.jpg',
    output_path='output.jpg'
)

# 输出结果
for result in results:
    print(f"姓名: {result['name']}")
    print(f"置信度: {result['confidence']:.2%}")
```

### 3. 实时摄像头识别

```python
from face_recognition import FaceRecognizer

recognizer = FaceRecognizer('known_faces')
recognizer.recognize_from_webcam()
```

按 `q` 键退出摄像头识别。

### 4. 直接运行脚本

```bash
python face_recognition.py
```

## 参数调整

### 识别容差值 (tolerance)

`FaceRecognizer` 类中的 `tolerance` 参数控制识别的严格程度：

- **较小值** (如 0.4): 更严格，只识别非常相似的人脸
- **中等值** (如 0.6): 平衡，默认设置
- **较大值** (如 0.8): 更宽松，可能识别错误

```python
recognizer.tolerance = 0.5  # 调整容差值
```

### 处理帧率

在 `recognize_from_webcam()` 中调整 `process_every_n_frames` 参数以提高性能：

```python
recognizer.recognize_from_webcam(process_every_n_frames=3)  # 每3帧处理一次
```

## 提高识别准确度的建议

1. **提供充足的训练数据**: 每个人至少2-5张照片，包含不同角度、光线和表情
2. **图片质量**: 使用高分辨率、清晰的人脸照片
3. **多样性**: 包含不同的光线条件、背景和拍摄距离
4. **调整容差值**: 根据实际情况调整 `tolerance` 参数
5. **使用GPU**: 如果有NVIDIA GPU，可以配置CUDA以加快处理速度

## 常见问题

### Q: 识别精度不高怎么办？
**A**: 
- 增加训练数据（每人至少3-5张高质量照片）
- 减小 `tolerance` 值（更严格的匹配）
- 确保照片中的人脸足够清晰和明显

### Q: 摄像头运行很卡怎么办？
**A**: 
- 增加 `process_every_n_frames` 值（如改为3或4）
- 降低输入视频分辨率
- 使用GPU加速

### Q: 识别速度太慢怎么办？
**A**: 
- 减少 `known_faces` 目录中的图片数量
- 使用 GPU 加速（需要配置 CUDA）
- 调整处理参数以跳过更多帧

### Q: 如何在GPU上运行？
**A**: 需要额外配置（超出本文档范围）。参考 [face_recognition 文档](https://github.com/ageitgey/face_recognition)

## 性能指标

- **图片识别**: 1-5秒（取决于图片大小和人脸数量）
- **摄像头识别**: 约10-20 FPS（使用默认参数）
- **识别准确度**: 99%+ （在高质量照片上）

## 许可证

MIT

## 参考资源

- [face_recognition 库](https://github.com/ageitgey/face_recognition)
- [OpenCV 文档](https://docs.opencv.org/)
- [dlib 库](http://dlib.net/)

## 注意事项

- ⚠️ 本项目仅供学习和研究使用
- ⚠️ 使用前请确保遵守当地法律和隐私政策
- ⚠️ 不建议在生产环境中直接使用，建议进行充分的安全评估

## 更新日志

### v1.0 (2024)
- 初始版本发布
- 支持图片和摄像头识别
- 支持自定义已知人脸数据库
