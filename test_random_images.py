# from PIL import Image
# import pandas as pd

# # تحميل النموذج المدرب
# model.load_state_dict(torch.load('tire_classification_model.pth'))
# model.eval()

# # مجلد الصور العشوائية
# test_folder = r"C:\Users\amrsh\OneDrive\Desktop\TaskPython\Task6\data\random"
# results = []

# for img_name in os.listdir(test_folder):
#     img_path = os.path.join(test_folder, img_name)
#     image = Image.open(img_path).convert('RGB')
#     image = transform(image).unsqueeze(0).to(device)

#     with torch.no_grad():
#         outputs = model(image)
#         _, predicted = torch.max(outputs, 1)
#         label = train_data.classes[predicted.item()]
#         results.append((img_name, label))

# # حفظ النتائج
# df = pd.DataFrame(results, columns=['Image', 'Predicted'])
# df.to_csv('test_results.csv', index=False)
# print("Results saved to test_results.csv")
import os
from PIL import Image
import torch
from torchvision import transforms, models
import pandas as pd

# إعداد الجهاز
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# تحميل النموذج
model = models.resnet18(weights=None)
num_classes = 4  # عدّل حسب عدد التصنيفات عندك
model.fc = torch.nn.Linear(model.fc.in_features, num_classes)
model.load_state_dict(torch.load('tire_classification_model.pth', map_location=device))
model.to(device)
model.eval()


transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])


test_folder = r'C:\Users\amrsh\OneDrive\Desktop\TaskPython\Task6\data\random'
results = []

class_names = ['side', 'OCR', 'MultiTires', 'front']


for img_name in os.listdir(test_folder):
    img_path = os.path.join(test_folder, img_name)
    image = Image.open(img_path).convert('RGB')
    image = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(image)
        _, predicted = torch.max(outputs, 1)
        label = class_names[predicted.item()]
        results.append((img_name, label))


df = pd.DataFrame(results, columns=['Image', 'Predicted'])
df.to_csv('random_test_results.csv', index=False)
print("Results saved to random_test_results.csv")
