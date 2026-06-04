from PIL import Image
image = Image.open('i.jpeg')
image.show()
image.save('i.jpeg')
print(f"Формат:{image.format}")
print(f"Цветовая модель:{image.mode}")
print(f"Размер изображения:{image.size}")
