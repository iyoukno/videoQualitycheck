'''
@Project ：test 
@File    ：over_bright.py
@Author  ：yuk
@Date    ：2025/4/7 11:55 
description：过亮过暗检测
'''
import time

import cv2
import matplotlib.pyplot as plt
import numpy as np



def func1():
    '''
    灰度图均值为图像平均亮度(太单一了不行)
    :return:
    '''
    img = cv2.imread(r'img/13.jpg', cv2.IMREAD_COLOR)
    img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    img_gray = img_gray / 255
    # 灰度图算均值
    mean_val = np.mean(img_gray)
    # 灰度直方图
    # histogram = cv2.calcHist([img_gray], [0], None, [256], [0, 256])
    # plt.plot(histogram)
    # plt.title('Brightness Histogram')
    # plt.xlabel('Brightness')
    # plt.ylabel('Frequency')
    # plt.show()
    return mean_val


def func2():
    '''
    估计感知亮度：L* 是介于 0（黑色）和 100（白色）之间的值，其中 50 是可感知的“中间灰色”
    参考：https://stackoverflow.com/questions/596216/formula-to-determine-perceived-brightness-of-rgb-color
    :return:
    '''
    img = cv2.imread(r'img/7.jpg', cv2.IMREAD_COLOR)
    # 感知亮度
    normal_img = img / 255
    # print(normal_img)
    s_idx = np.where(normal_img <= 0.04045)
    b_idx = np.where(normal_img > 0.04045)
    normal_img[s_idx] = normal_img[s_idx] / 12.92
    normal_img[b_idx] = ((normal_img[b_idx] + 0.055) / 1.055) ** 2.4
    Y = normal_img[..., 0] * 0.2126 + normal_img[..., 1] * 0.7152 + normal_img[..., 2] * 0.0722
    y_s_idx = np.where(Y <= (216 / 24389))
    y_b_idx = np.where(Y > (216 / 24389))
    Y[y_s_idx] = Y[y_s_idx] * (24389 / 27)
    Y[y_b_idx] = np.power(Y[y_b_idx], (1 / 3)) * 116 - 16
    L = Y
    print(L.mean())
    if L.mean() < 40:
        print('图片过暗')
    if L.mean() > 70:
        print('图片过亮')



if __name__ == '__main__':

    # func2()
    func1()
