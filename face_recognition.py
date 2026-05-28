import cv2
import face_recognition
import numpy as np
import os
from pathlib import Path

class FaceRecognizer:
    """人脸识别类"""
    
    def __init__(self, known_faces_dir='known_faces'):
        """
        初始化人脸识别器
        
        Args:
            known_faces_dir: 存放已知人脸图片的目录路径
        """
        self.known_faces_dir = known_faces_dir
        self.known_face_encodings = []
        self.known_face_names = []
        self.tolerance = 0.6  # 人脸匹配容差值
        
        # 加载已知人脸
        self._load_known_faces()
    
    def _load_known_faces(self):
        """从目录加载已知人脸的编码"""
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)
            print(f"已创建目录: {self.known_faces_dir}")
            print("请将已知人脸的图片放入此目录，文件名将作为人名")
            return
        
        print("正在加载已知人脸...")
        for person_name in os.listdir(self.known_faces_dir):
            person_dir = os.path.join(self.known_faces_dir, person_name)
            
            if not os.path.isdir(person_dir):
                continue
            
            for image_name in os.listdir(person_dir):
                image_path = os.path.join(person_dir, image_name)
                
                try:
                    # 加载图片
                    image = face_recognition.load_image_file(image_path)
                    
                    # 获取人脸编码
                    face_encodings = face_recognition.face_encodings(image)
                    
                    if face_encodings:
                        self.known_face_encodings.append(face_encodings[0])
                        self.known_face_names.append(person_name)
                        print(f"已加载: {person_name}/{image_name}")
                except Exception as e:
                    print(f"加载失败 {image_path}: {e}")
        
        print(f"共加载 {len(self.known_face_encodings)} 张人脸")
    
    def recognize_faces_in_image(self, image_path, output_path=None):
        """
        识别图片中的人脸
        
        Args:
            image_path: 输入图片路径
            output_path: 输出图片路径（可选，会在检测到的人脸上标记）
        
        Returns:
            识别结果列表，包含每个检测到的人脸信息
        """
        print(f"\n正在识别图片: {image_path}")
        
        # 加载图片
        image = face_recognition.load_image_file(image_path)
        image_cv2 = cv2.imread(image_path)
        
        # 检测人脸位置和编码
        face_locations = face_recognition.face_locations(image)
        face_encodings = face_recognition.face_encodings(image, face_locations)
        
        results = []
        
        for face_encoding, face_location in zip(face_encodings, face_locations):
            # 与已知人脸进行比对
            matches = face_recognition.compare_faces(
                self.known_face_encodings, 
                face_encoding, 
                tolerance=self.tolerance
            )
            name = "Unknown"
            confidence = 0
            
            # 计算人脸距离
            face_distances = face_recognition.face_distance(
                self.known_face_encodings, 
                face_encoding
            )
            
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = self.known_face_names[best_match_index]
                    confidence = 1 - face_distances[best_match_index]
            
            results.append({
                'name': name,
                'confidence': confidence,
                'location': face_location
            })
            
            print(f"检测到: {name} (置信度: {confidence:.2%})")
        
        # 如果指定了输出路径，绘制检测结果并保存
        if output_path and image_cv2 is not None:
            self._draw_faces(image_cv2, results, output_path)
        
        return results
    
    def _draw_faces(self, image, results, output_path):
        """在图片上绘制人脸和标签"""
        for result in results:
            top, right, bottom, left = result['location']
            name = result['name']
            confidence = result['confidence']
            
            # 绘制矩形框
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(image, (left, top), (right, bottom), color, 2)
            
            # 绘制文本标签
            label = f"{name} ({confidence:.2%})" if name != "Unknown" else name
            cv2.rectangle(image, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
            cv2.putText(image, label, (left + 6, bottom - 6), 
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
        
        cv2.imwrite(output_path, image)
        print(f"已保存结果到: {output_path}")
    
    def recognize_from_webcam(self, process_every_n_frames=2):
        """
        使用摄像头进行实时人脸识别
        
        Args:
            process_every_n_frames: 每处理N帧进行一次识别（提高性能）
        """
        print("\n开始摄像头识别 (按 'q' 退出)")
        
        video_capture = cv2.VideoCapture(0)
        
        # 预设值
        process_this_frame = True
        face_locations = []
        face_encodings = []
        face_names = []
        
        while True:
            ret, frame = video_capture.read()
            
            if not ret:
                print("无法读取摄像头")
                break
            
            # 缩小帧以加快处理速度
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb_small_frame = small_frame[:, :, ::-1]
            
            # 每N帧处理一次
            if process_this_frame:
                face_locations = face_recognition.face_locations(rgb_small_frame)
                face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
                face_names = []
                
                for face_encoding in face_encodings:
                    matches = face_recognition.compare_faces(
                        self.known_face_encodings, 
                        face_encoding, 
                        tolerance=self.tolerance
                    )
                    name = "Unknown"
                    confidence = 0
                    
                    face_distances = face_recognition.face_distance(
                        self.known_face_encodings, 
                        face_encoding
                    )
                    
                    if len(face_distances) > 0:
                        best_match_index = np.argmin(face_distances)
                        if matches[best_match_index]:
                            name = self.known_face_names[best_match_index]
                            confidence = 1 - face_distances[best_match_index]
                    
                    face_names.append((name, confidence))
            
            process_this_frame = not process_this_frame
            
            # 显示结果
            for (top, right, bottom, left), (name, confidence) in zip(face_locations, face_names):
                top *= 4
                right *= 4
                bottom *= 4
                left *= 4
                
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                
                label = f"{name} ({confidence:.2%})" if name != "Unknown" else name
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
                cv2.putText(frame, label, (left + 6, bottom - 6), 
                           cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)
            
            cv2.imshow('Face Recognition', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        video_capture.release()
        cv2.destroyAllWindows()


def main():
    """主函数 - 使用示例"""
    
    # 创建人脸识别器
    recognizer = FaceRecognizer('known_faces')
    
    # 示例 1: 识别图片
    if os.path.exists('test_image.jpg'):
        results = recognizer.recognize_faces_in_image(
            'test_image.jpg',
            output_path='output.jpg'
        )
    else:
        print("test_image.jpg 不存在，跳过图片识别")
    
    # 示例 2: 使用摄像头实时识别
    # 取消注释以下行来启用摄像头功能
    # recognizer.recognize_from_webcam()


if __name__ == '__main__':
    main()
