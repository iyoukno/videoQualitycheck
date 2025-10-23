'''
@Project ：test 
@File    ：gen_noise_img.py
@Author  ：yuk
@Date    ：2025/5/19 16:12 
description：
'''
import cv2
import numpy as np
import random


def sp_noise(image, prob=0.05):
    '''
    添加椒盐噪声
    prob:噪声比例
    '''
    output = np.zeros(image.shape, np.uint8)
    thres = 1 - prob
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            rdn = random.random()
            if rdn < prob:
                output[i][j] = 0
            elif rdn > thres:
                output[i][j] = 255
            else:
                output[i][j] = image[i][j]
    # return output
    # print(output)
    cv2.imshow("img", output)
    cv2.waitKey(0)
    cv2.imwrite("noise_img/sp_13.jpg", output)


def gasuss_noise(image, mean=0.2, var=0.005):
    '''
      添加高斯噪声
      mean : 均值
      var : 方差
    '''
    image = np.array(image / 255, dtype=float)
    noise = np.random.normal(mean, var ** 0.5, image.shape)
    out = image + noise
    if out.min() < 0:
        low_clip = -1.
    else:
        low_clip = 0.
    out = np.clip(out, low_clip, 1.0)
    out = np.uint8(out * 255)
    cv2.imshow("gasuss", out)
    # return out
    cv2.waitKey(0)
    cv2.imwrite("noise_img/gas_13.jpg", out)


sp_noise(cv2.imread("img/13.jpg",cv2.IMREAD_COLOR))
gasuss_noise(cv2.imread("img/13.jpg", cv2.IMREAD_COLOR))