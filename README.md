# LuckyStudents
> 面向 45 人班级的课堂随机点名工具
> A random roll-call tool for classes of 45 students

一款使用 Python + Tkinter 开发的简易 GUI 抽签程序，专为课堂随机抽取学生设计，操作直观简单。
A simple GUI lottery program built with Python + Tkinter, designed for classroom random roll call with an intuitive interface.

## ✨ 特性 / Features
- 两种抽取模式自由切换 / Two draw modes available
  - **可重复抽取 (Repeatable)**：学号可以多次被抽到
  - **不重复抽取 (Non-repeatable)**：已抽中学生不会再次选出；全部抽完自动提示并清空记录
- 抽取历史实时展示在列表框 / Draw history displayed in listbox in real time
- 原生 Python GUI，依赖少，可打包为独立 Windows 程序
  Native Python GUI with few dependencies, can be packaged into a standalone Windows executable

## 🚀 快速上手 / Getting Started
### 方式一：运行源码 / Run source code
需要自带 Tkinter 的 Python 3
Requires Python 3 with built-in Tkinter
```bash
python LuckyStudents.py
```

### 方式二：下载可执行文件 / Download exe
在Release中下载**LuckyStudents.exe**，由pyinstaller打包，可直接运行
