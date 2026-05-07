from PIL import Image, ImageDraw, ImageFont

print("Генератор мемов запущен!")

top_text = input("ввидите верхняя часть")
bottom_text = input("ввидите нижняя часть")
print(top_text, bottom_text)

print("Список картинок:")
print("1. Кот в ресторане")
print("2. Кот в очках")
print("3. .☺.?")

image_number = int(input("☺Ввидите № картинки☻"))

if image_number == 1:
    image_file = "Кот в ресторане.png"

else:
    image_file = "Кот в очках.png"
image = Image.open(image_file)
width, height = image.size

draw = ImageDraw.Draw(image)

font = ImageFont.truetype("arial.ttf",size=70)

text = draw.textbbox((0,0),top_text,font=font)
text_width = text[2]

draw.text(((width - text_width) / 2, 10,), top_text, font=font,fill="black")

draw.text((0,100),bottom_text,font=font,fill="black")
text_width = text[2]
text_height = text[3]

draw.text(((width - text_width) / 2, height - text_height - 10), bottom_text, font=font,fill="black")



image.save("new memeddfghdgf.png")