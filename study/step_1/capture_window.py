import ctypes
import time

import cv2
import mss
import numpy as np
import win32gui


H_min, S_min, V_min = 82, 120, 100
H_max, S_max, V_max = 102, 255, 255



# 防止 Windows 125% / 150% 缩放导致抓到的区域偏移
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    ctypes.windll.user32.SetProcessDPIAware()

# 把这里改成你从练习 A 里看到的窗口名称关键词（不用写全名）
TARGET_NAME = "Window Capture"


def find_window_by_name(keyword):
    """对应你 C++ 里的 getWindowHWND：根据名称关键词找窗口"""
    found = []

    def callback(hwnd, extra):
        if win32gui.IsWindowVisible(hwnd) and win32gui.IsWindowEnabled(hwnd):
            title = win32gui.GetWindowText(hwnd)
            # .lower() 是全转成小写再比对，避免大小写对不上
            if keyword.lower() in title.lower():
                found.append((hwnd, title))

    win32gui.EnumWindows(callback, None)

    if len(found) == 0:
        return None, None
    return found[0]  # 返回第一个匹配的 (hwnd, title)


def get_window_region(hwnd):
    """对应你 C++ 里的 getWindowLoc：获取窗口内部画面(不含标题栏和边框)"""
    # 获取窗口内部(客户区)的宽和高
    _, _, width, height = win32gui.GetClientRect(hwnd)
    # 把窗口内部左上角 (0, 0) 转成它在整个屏幕上的坐标
    left, top = win32gui.ClientToScreen(hwnd, (0, 0))
    return {"left": left, "top": top, "width": width, "height": height}


# 1. 先按名称找窗口
hwnd, title = find_window_by_name(TARGET_NAME)

if hwnd is None:
    print(f"没找到名称包含 '{TARGET_NAME}' 的窗口！")
    exit()

print(f"成功锁定窗口：{title} (句柄={hwnd})")

cv2.namedWindow("Window Capture", cv2.WINDOW_NORMAL)

# 2. 只抓取这个窗口里面的画面
with mss.mss() as sct:
    prev_time = time.time()

    while win32gui.IsWindow(hwnd):
        # 如果窗口最小化了，暂停等待恢复（同时仍可按 q 退出）
        if win32gui.IsIconic(hwnd):
            time.sleep(0.1)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            continue

        # 每一帧都重新算一次位置，这样你拖动窗口时画面也会跟着走
        region = get_window_region(hwnd)
        if region["width"] <= 0 or region["height"] <= 0:
            continue

        raw_img = sct.grab(region)
        img = np.array(raw_img)
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        now_time = time.time()
        dt = now_time - prev_time
        fps = 1 / dt if dt > 0 else 0
        prev_time = now_time
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        mask = cv2.inRange(hsv, np.array([H_min, S_min, V_min]), np.array([H_max, S_max, V_max]))

        height, width = frame.shape[:2]
        cx = int (width / 2)
        cy = int (height / 2)


        cv2.line(frame, (cx - 10, cy), (cx + 10, cy), (0, 0, 255), 2)
        cv2.line(frame, (cx, cy - 10), (cx, cy + 10), (0, 0, 255), 2)

        min_dist = float("inf")   # 正无穷大，保证第一个合格的球一定比它近
        best_target = None        # 用来记住最近那颗球的 (tx, ty)   

        #找所有白色区域的外轮廓
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area < 200 :
                continue
            x, y, w, h = cv2.boundingRect(cnt)
            tx = int(x+(w/2))
            ty = int(y+(h/2))


            dx = tx - cx
            dy = ty - cy

            dist = (dx ** 2 + dy ** 2) ** 0.5

            if dist < min_dist :
                min_dist = dist
                best_target = (tx, ty)





            radius = int((w + h)/4)
            cv2.circle(frame, (tx, ty), radius, (0, 255, 0), -1)


        if best_target is not None:
            target_x, target_y = best_target
            # 在这里画线、算 dx 和 dy
            dx_target = target_x - cx
            dy_target = target_y - cy
            cv2.line(frame, (cx, cy), (target_x, target_y), (0, 255, 255), 2)




        cv2.imshow("hsv", mask)
        cv2.imshow("Window Capture", frame)


        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):
            cv2.imwrite("aimlab_test.png", frame)
            print("图片保存下来了！")
        elif key == ord("q"):
            print("退出程序")
            break

cv2.destroyAllWindows()