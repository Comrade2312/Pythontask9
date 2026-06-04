from PIL import Image, ImageFilter
files=['1.jpg','2.jpg','3.jpg','4.jpg','5.jpg']
for i in files:
    image = Image.open(i)
    image = image.filter(ImageFilter.FIND_EDGES)
    image.save('D:/UserFolders/Desktop/9 and 10/1-5/Б{}'.format(i))












"""Подготовьте 5 графических файлов с именами 1.jpg, 2.jpg, 3.jpg, 4.jpg, 5.jpg.
 Напишите программу, которая применит ко всем этим файлам сразу любой фильтр
 (кроме размытия, т.к. он рассматривался на лекции).
 Сохраните изображения в новую папку под новыми именами."""