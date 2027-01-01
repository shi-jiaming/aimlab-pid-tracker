import ctypes 


MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004


def move_mouse_relative(dx, dy):
    """相对移动鼠标（3D 射击游戏必须用相对移动，不能用绝对屏幕坐标）"""
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, int(dx), int(dy), 0, 0)


def click_mouse():
    """模拟鼠标左键单击"""
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTDOWN, 0, 0, 0, 0)
    ctypes.windll.user32.mouse_event(MOUSEEVENTF_LEFTUP, 0, 0, 0, 0)


def is_key_down(vk_code):
    """检测某个键此刻是否正被按住（就算游戏窗口在最前面也有效！）"""
    return (ctypes.windll.user32.GetAsyncKeyState(vk_code) & 0x8000) != 0