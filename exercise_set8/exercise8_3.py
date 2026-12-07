from PIL import Image, ImageDraw, ImageText


img = Image.new('RGB', (500, 300), (184, 93, 252))
draw = ImageDraw.Draw(img)

greeting = "Greetings from the photo!"
draw.text((100, 225), greeting, fill=(250, 12, 56))

draw.polygon([(200,100), (400, 100), (300, 250)], fill=(237, 237, 237))
draw.ellipse((250, 100, 350, 200), fill=(34, 108, 245))

img.save("pillow_test.png")