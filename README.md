# Aimlab PID Target Tracker

一个基于 **OpenCV 视觉识别** 与 **增量式 PID 闭环控制** 的简易 Aimlab 窗口目标追踪程序。本项目主要用于个人代码复健、计算机视觉与控制算法的结合练习。

---

![video](./video.gif)

---

![61faec1febc7812288be108ee5378f6b](./61faec1febc7812288be108ee5378f6b.png)

---

## 📁 目录结构

```text
.
└── study/
    └── aimlab/
        ├── capture_window.py   # 主程序入口（画面截取、HSV 识别与控制主循环）
        ├── Ctrl_PID.py         # 增量式 PID 控制器实现
        └── control_mouse.py    # 基于 Win32 API 的鼠标相对位移与热键监听
```

运行程序后按下 `shift`键即可运行程序