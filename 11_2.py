from PIL import Image
import os

source_folder = r"D:\Python\11\images"

allowed_extensions = {".jpg", ".jpeg", ".png"}

for filename in os.listdir(source_folder):
    filepath = os.path.join(source_folder, filename)
    ext = os.path.splitext(filename)[1].lower()

    if os.path.isfile(filepath) and ext in allowed_extensions:
        img = Image.open(filepath)
        print(f"Файл: {filename}")
        print(f"  Размер: {img.size} пикселей")
        print(f"  Формат: {img.format}")
        print(f"  Цветовая модель: {img.mode}")
        print()
    else:
        if os.path.isfile(filepath):
            print(f"Пропущен (не jpg/png): {filename}")
