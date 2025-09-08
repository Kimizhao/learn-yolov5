# train_demo.py
"""
YOLOv5 新手入门训练脚本（推荐方式）
本脚本通过subprocess自动调用YOLOv5官方train.py进行训练。
适合零基础用户，详细注释帮助理解每一步。
"""

import subprocess
import os

# 1. 检查YOLOv5官方代码是否存在
# 假设yolov5官方代码已下载到本项目的'yolov5'子目录
YOLOV5_DIR = os.path.join(os.path.dirname(__file__), 'yolov5')
train_py = os.path.join(YOLOV5_DIR, 'train.py')

if not os.path.exists(train_py):
    print('未检测到yolov5官方代码，请先从 https://github.com/ultralytics/yolov5 下载并放到本项目yolov5目录下！')
    exit(1)

# 2. 配置训练参数
img_size = '640'  # 输入图片尺寸
batch_size = '16' # 批大小
epochs = '3'      # 训练轮数
data = 'coco128.yaml'  # 数据集配置文件
weights = 'yolov5s.pt' # 预训练权重

# 3. 调用YOLOv5官方train.py进行训练
cmd = [
    'python', train_py,
    '--img', img_size,
    '--batch', batch_size,
    '--epochs', epochs,
    '--data', data,
    '--weights', weights
]

print('开始训练YOLOv5...')
result = subprocess.run(cmd)

if result.returncode == 0:
    print('训练完成！请在yolov5/runs/train目录下查看训练结果。')
else:
    print('训练过程中发生错误，请检查输出信息。')
