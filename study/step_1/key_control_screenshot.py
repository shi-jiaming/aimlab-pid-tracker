import cv2
import mss
import numpy as np




cv2.namedWindow("Step 1", cv2.WINDOW_NORMAL)

# 1.打开截图工具,  
# 2.with 的意思是：“用完自动关机”，它会自动释放内存，防止电脑越跑越卡
# 3.mss.mss()表示启动这个截图工具
with mss.mss() as sct:
        while True:
            # 截取主屏幕（monitors[1] 代表主屏幕）
            raw_img = sct.grab(sct.monitors[1])

            
            # 转换成 Numpy 数组（Opencv 只能处理这种格式）
            img = np.array(raw_img)
            frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

            cv2.imshow("Step 1", frame)

            key = cv2.waitKey(30) & 0xFF


            if key == ord('s'):
                cv2.imwrite("aimlab_test.png", frame)
                print("图片保存下来了！")
            elif key == ord('q'):
                print("退出程序")
                break


print("图片形状：", frame.shape)

cv2.destroyAllWindows()


