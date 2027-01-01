import win32gui


def show_window(hwnd, extra):
    # 只看可见的、且有标题的窗口
    if win32gui.IsWindowVisible(hwnd):
        title = win32gui.GetWindowText(hwnd)
        if title:
            print(f"句柄(ID): {hwnd}  |  窗口名称: {title}")


# 让 Windows 把所有窗口一个个交给 show_window 检查
win32gui.EnumWindows(show_window, None)
