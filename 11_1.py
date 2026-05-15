from PIL import Image, ImageFilter
import os

source_folder = r"D:\Python\11\images"

output_folder = "filtred"

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(source_folder):
    filepath = os.path.join(source_folder, filename)

    if os.path.isfile(filepath):
        img = Image.open(filepath)
        filtered = img.filter(ImageFilter.SHARPEN)
        output_path = os.path.join(output_folder, f"filtered_{filename}")
        filtered.save(output_path)
        print(f"Обработан: {filename} → {output_path}")

print("Готово!")
