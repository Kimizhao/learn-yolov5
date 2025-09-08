# learn-yolov5

本项目旨在帮助新手从零开始学习YOLOv5目标检测。内容包括：

- 环境配置
- 数据集准备
- 基础训练与推理代码
- 逐步学习指引

## 快速开始

1. 安装Python 3.8+
2. 克隆YOLOv5官方仓库
3. 安装依赖：`pip install -r requirements.txt`
4. 运行示例训练脚本

详细教程请见各子目录及注释。

## 训练过程示例

本项目已成功完成YOLOv5新手训练流程，具体步骤如下：

1. 下载YOLOv5官方代码到本项目的`yolov5`子目录：

   ```bash
   git clone https://github.com/ultralytics/yolov5.git
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   pip install -r yolov5/requirements.txt
   ```

3. 数据集准备：已包含`datasets/coco128`小型样例数据集，适合新手快速体验。

4. 运行训练脚本：

   ```bash
   python train_demo.py
   ```

   - 脚本会自动调用`yolov5/train.py`，使用`coco128.yaml`和`yolov5s.pt`权重进行3个epoch的训练。
   - 训练日志和结果会保存在`yolov5/runs/train/`目录下。

训练过程如有依赖报错，请根据提示补充安装缺失的库。

## 推理过程示例

训练完成后，你可以使用如下两种方式进行推理：

1. 命令行推理（推荐新手）

   ```bash
   python yolov5/detect.py --weights yolov5/runs/train/exp/weights/best.pt --img 640 --source test.jpg
   ```

   - 推理结果会保存在 `yolov5/runs/detect/` 目录下。

2. Python 脚本推理

   已提供 `infer_demo.py` 脚本，内容如下：

   ```python
   import torch
   from PIL import Image

   # 加载训练好的模型权重
   model = torch.hub.load('ultralytics/yolov5', 'custom', path='yolov5/runs/train/exp/weights/best.pt', source='local')
   img = Image.open('test.jpg')  # 替换为你的图片路径
   results = model(img)
   results.show()  # 弹窗显示
   results.save()  # 保存到runs/detect/目录
   print('推理完成，结果已保存到runs/detect/')
   ```

   - 只需将 `test.jpg` 替换为你自己的图片路径即可。
   - 推理结果同样会保存在 `runs/detect/` 目录下。

如需批量推理、视频推理或结果可视化等进阶用法，可参考YOLOv5官方文档或向我提问。

---
