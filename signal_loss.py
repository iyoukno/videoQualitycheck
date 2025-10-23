'''
@Project ：test 
@File    ：signal_loss.py
@Author  ：yuk
@Date    ：2025/5/29 15:54 
description：信号丢失
用图像二维熵的方式来计算
'''

import cv2
import numpy as np

img = cv2.imread(r'img/10.jpg',cv2.IMREAD_COLOR)

def signal_loss_det(img):
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) * 1.0

    mean_kernel = np.array([[1, 1, 1],
                   [1, 0, 1],
                   [1, 1, 1]])

    # img 的领域均值图
    # 这里忽略原图的最外面四条边，因为对熵的计算不影响，若有需要可先将原图padding一下
    mean_map = cv2.filter2D(img_gray, -1, kernel=mean_kernel, borderType=cv2.BORDER_REFLECT_101)

    mean_map /= 8

    mean_map = mean_map.astype(int)

    # 算P（i,j）, i是图像某点位置的像素值，j是该点的领域均值，（i,j）就是这点的像素值与邻域均值构成的二元组，P（i,j）就是这个二元组出现的概率

    h, w = mean_map.shape[:2]

    EntropyMap = np.zeros((256, 256), dtype=int)


    for row in range(h):
        for col in range(w):
            i = int(img_gray[row, col])
            j = mean_map[row, col]
            # 将图像中的像素信息转换为熵图的下标位置，值即为频数（i,j 向下取整， 对熵的计算会有小偏差，但影响不大）
            EntropyMap[i, j] += 1

    P_EntroyMap = EntropyMap / (h*w)
    H = np.sum(-(P_EntroyMap * np.log(P_EntroyMap + 1e-5)))
    print(H)

    if H < 5:
        print('信号丢失')
signal_loss_det(img)