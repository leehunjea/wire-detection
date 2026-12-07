import cv2
import torch
import torchvision.transforms as transforms

model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)

preprocess = transforms.Compose([
    transforms.ToTensor(),
    transforms.Resize(640),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

img1 = cv2.imread('Test5.jpg')
img2 = cv2.imread('Test4.jpg')

results1 = model(preprocess(img1).unsqueeze(0))
results2 = model(preprocess(img2).unsqueeze(0))

masks1 = results1.render()[0]
masks2 = results2.render()[0]

diff = cv2.absdiff(img1, img2)
diff[masks1 == 0] = 0
diff[masks2 != 0] = 0

cv2.imshow('Change Detection', diff)
cv2.waitKey(0)
cv2.destroyAllWindows()