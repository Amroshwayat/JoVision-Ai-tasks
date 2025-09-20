from PIL import Image

def color_to_black(img):

   
    img = img.convert("RGB")
    width, height = img.size

   
    gray_img = Image.new("RGB", (width, height))

  
    for x in range(width):
        for y in range(height):
            r, g, b = img.getpixel((x, y))
            gray = int(0.299 * r + 0.587 * g + 0.114 * b)
            gray_img.putpixel((x, y), (gray, gray, gray))

    return gray_img


if __name__ == "__main__":
    img = Image.open("crepe.jpg")  
    gray_image = color_to_black(img)
    gray_image.show()  
    gray_image.save("crepe_gray.jpg")  
