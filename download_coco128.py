"""
coco128数据集下载与格式转换脚本
本脚本用于自动下载coco128数据集，并可选将COCO格式转换为YOLO格式。
适合新手快速准备目标检测数据。
"""

import os
import subprocess

# 1. 下载coco128数据集（官方脚本）
def download_coco128(target_dir='datasets'):
    os.makedirs(target_dir, exist_ok=True)
    script_path = os.path.join(os.path.dirname(__file__), 'yolov5', 'data', 'scripts', 'get_coco128.sh')
    if not os.path.exists(script_path):
        print('未找到yolov5/data/scripts/get_coco128.sh，请确保已下载YOLOv5官方代码。')
        return
    print('开始下载coco128数据集...')
    subprocess.run(['bash', script_path], cwd=target_dir)
    print('coco128数据集下载完成！')

if __name__ == '__main__':
    download_coco128()
    print('如需COCO转YOLO格式，可参考Ultralytics的COCO2YOLO工具：https://github.com/ultralytics/COCO2YOLO')
