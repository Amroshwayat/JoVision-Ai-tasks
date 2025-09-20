from PIL import Image
import os
from openpyxl import Workbook

def detect_pressure_from_line(img_path):
   
    img = Image.open(img_path).convert("RGB")
    width, height = img.size


    line_height = 10
    bottom_line = img.crop((width//2, height - line_height, width, height))  

    finger_width = bottom_line.width // 5
    finger_values = []

    for i in range(5):
        x_start = i * finger_width
        x_end = (i + 1) * finger_width

        finger_region = bottom_line.crop((x_start, 0, x_end, bottom_line.height))

        green_pixels = 0
        red_pixels = 0
        total_pixels = finger_region.width * finger_region.height

        for x in range(finger_region.width):
            for y in range(finger_region.height):
                r, g, b = finger_region.getpixel((x, y))
                if g > r and g > b:  
                    green_pixels += 1
                elif r > g and r > b: 
                    red_pixels += 1

    
        finger_values.append(1 if green_pixels > red_pixels else 0)

    return finger_values

def process_folder(folder_path, excel_path="finger_pressure.xlsx"):
    
    wb = Workbook()
    ws = wb.active
    ws.append(["Image", "Thumb", "Index", "Middle", "Ring", "Pinky"])

    for filename in os.listdir(folder_path):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            img_path = os.path.join(folder_path, filename)
            values = detect_pressure_from_line(img_path)
            ws.append([filename] + values)

    wb.save(excel_path)
    print(f"تم حفظ البيانات في {excel_path}")


if __name__ == "__main__":
    folder = r"C:\Users\amrsh\OneDrive\Desktop\task3"  
    process_folder(folder)
