# Single-Object-Tracking
该项目可以用于视频单物体跟踪。
给定目标选定的锚框，跟踪该物体。

![效果图片](demo/demo_image.png)

# 运行步骤
## 环境依赖
```
sudo apt update
sudo apt install ffmpeg
```

```
conda create -n single-object-tracking python=3.10
```

```
pip install -r requirements.txt
```

## 下载模型
```
modelscope download --model iic/cv_vitb_video-single-object-tracking_ostrack
```

## 获取锚框
```
python get_init_bbox.py
```

会获得一个锚框的数组（例如`[276, 174, 333, 260]`）
将其更新到`main.py`中

然后运行
```
python main.py
```

main中的参数都可以修改。

# 引用模型
使用了`iic/cv_vitb_video-single-object-tracking_ostrack`模型，特此鸣谢。

模型链接：https://www.modelscope.cn/models/iic/cv_vitb_video-single-object-tracking_ostrack
