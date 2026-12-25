#Name: pub_hero_mobile_3.png Width: 800, Height: 450
#Name: pub_hero_1.png Width: 1920, Height: 640
#Name: pub_hero_3.png Width: 1920, Height: 640
#Name: pub_hero_mobile_1.png Width: 800, Height: 450
#Name: pub_hero_2.png Width: 1920, Height: 640
#Name: pub_hero_mobile_2.png Width: 800, Height: 450

from PIL import Image
import glob
files = glob.glob("pub_hero*.png")
print(files)
for myimage in files:
    with Image.open(myimage) as img:
        width, height = img.size
        print(f"Name: {myimage} Width: {width}, Height: {height}")
