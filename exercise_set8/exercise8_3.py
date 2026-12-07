# importing module and font
from PIL import Image, ImageDraw, ImageText, ImageFont
font = ImageFont.truetype("arimo.ttf", size=16)

# printing color codes for users
# users can choose from these numbers
print("Color Code:\n"
      "Black =  1        Green =    2\n"
      "Red =    3        Yellow =   4\n"
      "Blue =   5        White =    6\n"
      "Purple=  7        Maroon=    8\n")

# input for text inside window
user_text = input("Enter text to display inside image:\n")
user_text = ImageText.Text(user_text, font=font)

# asking user to choose font color
bg_color = input("Choose color from color code:\n")
bg_color = int(bg_color)
fill = ""


img = Image.new('RGB', (500, 300), (184, 93, 252))
draw = ImageDraw.Draw(img)

# here the color code is used to assign color into font
# i have given some extra colors :)
if bg_color == 1:
    fill = "BLACK"
elif bg_color == 2:
    fill = "GREEN"
elif bg_color == 3:
    fill = "RED"
elif bg_color == 4:
    fill = "YELLOW"
elif bg_color == 5:
    fill = "BLUE"
elif bg_color == 6:
    fill = "WHITE"
elif bg_color == 7:
    fill = "PURPLE"
elif bg_color == 8:
    fill = "MAROON"
else:
    fill = "BLACK"


draw.text((50, 225), user_text, fill)
draw.polygon([(200,100), (400, 100), (300, 250)], fill=(237, 237, 237))
draw.ellipse((250, 100, 350, 200), fill=(34, 108, 245))

# used to save file into pillow_test.png
img.save("pillow_test.png")


# no Ai was used to write this code. :)