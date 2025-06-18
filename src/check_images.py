import cv2
import os
from PIL import Image
import numpy as np

def analyze_image(image_path):
    try:
        # Try PIL first
        pil_img = Image.open(image_path)
        print(f"\nAnalyzing: {image_path}")
        print(f"PIL Image Mode: {pil_img.mode}")
        print(f"PIL Image Size: {pil_img.size}")
        print(f"PIL Image Format: {pil_img.format}")
        
        # Try OpenCV
        cv_img = cv2.imread(image_path)
        if cv_img is not None:
            print(f"OpenCV Image Shape: {cv_img.shape}")
            print(f"OpenCV Image Type: {cv_img.dtype}")
            print(f"OpenCV Image Min/Max Values: {cv_img.min()}/{cv_img.max()}")
        else:
            print("OpenCV could not read the image")
            
    except Exception as e:
        print(f"Error analyzing {image_path}: {str(e)}")

def main():
    root_dir = "student_pics"
    student_dirs = os.listdir(root_dir)
    
    for student_id in student_dirs:
        student_path = os.path.join(root_dir, student_id)
        if os.path.isdir(student_path):
            print(f"\nAnalyzing images in: {student_path}")
            for image_file in os.listdir(student_path):
                if image_file.lower().endswith(('.jpg', '.jpeg', '.png')):
                    image_path = os.path.join(student_path, image_file)
                    analyze_image(image_path)

if __name__ == "__main__":
    main()
