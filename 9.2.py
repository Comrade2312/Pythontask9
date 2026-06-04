from PIL import Image
image = Image.open('i.jpeg')
images = image.reduce(3)
images.save('i2.jpeg')
imageup = image.transpose(Image.FLIP_TOP_BOTTOM)
imageup.save('i3.jpeg')
imageb = image.transpose(Image.FLIP_LEFT_RIGHT)
imageb.save('i4.jpeg')
imageb.show()









#imageup = imagesm.rotate(180)
"""Напишите программу, которая создает уменьшенную в три раза копию изображения.
 Получите горизонтальный и вертикальный зеркальный образ изображения.
 Сохраните изображения в текущую папку под новым именем."""