import keyboard
import tkinter as tk
from tkinter import messagebox
import threading

def show_message():
    """显示Hello World对话框"""
    root = tk.Tk()
    root.withdraw()  # 隐藏主窗口
    messagebox.showinfo("提示", "Hello World")
    root.destroy()

def on_hotkey():
    """热键触发时的回调函数"""
    # 在新线程中显示对话框，避免阻塞热键监听
    threading.Thread(target=show_message, daemon=True).start()

def main():
    """主函数"""
    # 注册全局热键 Ctrl+R
    keyboard.add_hotkey('ctrl+r', on_hotkey)
    
    print("程序已启动，按 Ctrl+R 显示消息框")
    print("按 Ctrl+C 退出程序")
    
    # 保持程序运行
    keyboard.wait()

if __name__ == "__main__":
    main()