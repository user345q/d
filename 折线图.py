#实例化一个对象就是指，有一个类，类中有各种参数，用该类声明一个对象就是实例化
import random
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from matplotlib import font_manager


fig=plt.figure(figsize=(10,8),dpi=100)#dpi实际掌管画布大小，设置画布得在传入plot之前，而不是在show之前
x=list(range(0,120))
y=[random.randint(10,100) for i in range(0,120)]
plt.plot(x,y)
    #控制坐标轴的计数,注意：控制坐标轴和坐标本身没有任何关系，只是更改坐标轴的显示
"""plt.xticks(x)#控制x轴显示，跟实际画图的各个坐标点无关
plt.yticks(range(min(y),max(y)+1))#y为随机数不能直接传入y的列表"""
    #控制坐标轴为汉字
_x=list(x)#[::10]表示切片操作，分别为起始位置，结束位置，步长
_x_xtick=["10.{}分".format(i) for i in range(0,60)]#列表生成式，{}和i对应，for循环既控制次数，也控制作为循环计数的i
_x_xtick+=["11.{}分".format(i) for i in range(0,60)]#列表可直接加和
plt.xticks(_x[::5],_x_xtick[::5],rotation=90)#让汉字和原坐标轴一一对应，并替换,rotation为旋转度数



plt.show()

"""figure图形图标的意思，在这里指的就是我们画的图
通过实例化一个figure并且传递参数，能够在后台自动使用该figure实例
在图像模糊的时候可以传入dpi参数，让图片更加清晰"""


