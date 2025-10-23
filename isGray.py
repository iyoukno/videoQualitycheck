'''
@Project ：test 
@File    ：isGray.py
@Author  ：yuk
@Date    ：2025/6/3 15:16 
description：
'''

import cv2
import matplotlib.pyplot as plt
import numpy as np



def isGray(img):

    b, g, r = cv2.split(img)

    img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    L2_b = cv2.norm(b, img_gray, cv2.NORM_L2)
    L2_g = cv2.norm(g, img_gray, cv2.NORM_L2)
    L2_r = cv2.norm(r, img_gray, cv2.NORM_L2)


    print(f"b通道L2范数：{L2_b},g通道L2范数：{L2_g},r通道L2范数：{L2_r}")

    L2 = (L2_b + L2_g + L2_r)/3
    if L2 < 10:
        print('该帧为黑白图像')

if __name__ == '__main__':
    img = cv2.imread(r'img/tw1.jpg', cv2.IMREAD_COLOR)
    isGray(img)