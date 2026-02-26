import streamlit as st
import tkinter as tk
import random
import threading
import time
def show_warm_tip():
    window=tk.Tk()
    screen_width=window.winfo_screenwidth()
    screen_height=window.winfo_screenheight()
    window_width=250
    window_height=60
    x=random.randrange(0,screen_width-window_width)
    y=random.randrange(0,screen_height-window_height)
    window.title('温馨提示')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    tips=['喜欢你没道理','情非得已','多笑一笑',
          '每天都要元气满满','保持好心情','好好爱自己','都是最棒的','福气骋骋',
          '顺顺利利','少一点烦恼','想你想你',
          '多吃一点','高兴就好','宣你宣你','还挺耐看的','乐乐乐乐','乐哥',
          '小孔在嘛'

          ]
    tip=random.choice(tips)
    bg_colors=['lightpink','skyblue','lightgreen',
              'lavender',
              'lightyellow','plum','coral',
              'bisque','aquamarine','mistyrose','honeydew',
              'lavenderblush','oldlace'
              ]
    bg=random.choice(bg_colors)
    label=tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑',16),
        width=30,
        height=3
    )
    label.pack(fill=tk.BOTH,expand=True)
    window.attributes('-topmost',True)
    window.mainloop()
threads=[]
for i in range(300):
    t=(
threading.Thread(target=show_warm_tip)
    )
    threads.append(t)
    time.sleep(0.005)
    threads[i].start()
