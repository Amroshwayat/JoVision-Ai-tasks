from PIL import Image
import pytesseract
import sys

# ضع مسار Tesseract هنا إذا لم يكن معرف في PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image_path):
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text
    except FileNotFoundError:
        return "Error: Image file not found."
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_text.py <image_path>")
    else:
        image_path = sys.argv[1]
        result = extract_text(image_path)
        print("Extracted Text:\n")
        print(result)
