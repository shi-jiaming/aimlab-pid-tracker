import cv2
import mss
import numpy as np


# 1.打开截图工具,  
# 2.with 的意思是：“用完自动关机”，它会自动释放内存，防止电脑越跑越卡
# 3.mss.mss()表示启动这个截图工具
with mss.mss() as sct:
    # 截取主屏幕（monitors[1] 代表主屏幕）
    raw_img = sct.grab(sct.monitors[1])

    #转换成 Numpy 数组（Opencv 只能处理这种格式）
    frame = np.array(raw_img)


print("图片形状：", frame.shape)


cv2.namedWindow("Step 1", cv2.WINDOW_NORMAL)
cv2.imshow("Step 1", frame)
cv2.waitKey(0)
cv2.destroyAllWindows


