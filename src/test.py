from PIL import Image
import os

def delete_mpo_formatted_images(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            image_path = os.path.join(root, file)
            try:
                img = Image.open(image_path)
                if img.format == "MPO":
                    os.remove(image_path)
                    print(f"Deleted (format=MPO): {image_path}")
            except Exception as e:
                print(f"Error checking {image_path}: {e}")

# Call the function on your student_pics folder
delete_mpo_formatted_images("student_pics")
