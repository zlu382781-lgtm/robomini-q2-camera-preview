# ROBOMINI 第 2 项 · USB 相机实时显示

[打开演示录像](02_camera_preview.mp4) · [查看相机预览代码](camera_preview.py)

在 Windows 上用 OpenCV 读取 USB 摄像头并实时显示画面。约 59 秒的桌面录像记录了移动纸张时画面实时更新，窗口中显示的外接摄像头设备号为 `1`，画面为 640×480，约 29 FPS。

## 复现

插入 USB 摄像头，在仓库根目录安装依赖并运行脚本。

```text
python -m pip install -r requirements.txt
python camera_preview.py --device 1
```

如果本机的外接相机分配了其他设备号，修改 `--device` 参数。在预览窗口内按 `Q` 退出。
