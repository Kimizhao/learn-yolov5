"""
infer_demo.py
YOLOv5新手推理脚本，支持加载自己训练的模型进行图片推理。
详细注释，适合零基础用户。
"""

import torch
from PIL import Image

# 1. 加载训练好的模型权重（请根据实际路径修改best.pt路径）
model = torch.hub.load('ultralytics/yolov5', 'custom', path='yolov5/runs/train/exp/weights/best.pt', source='local')

# 2. 加载待检测图片
img_path = 'test.jpg'  # 替换为你自己的图片路径
img = Image.open(img_path)

# 3. 推理
results = model(img)

# 4. 显示和保存结果
results.show()  # 弹窗显示
results.save()  # 保存到runs/detect/目录
print('推理完成，结果已保存到runs/detect/')
