'''
@Project ：test 
@File    ：video_occ_check.py
@Author  ：yuk
@Date    ：2025/4/3 11:53 
description：摄像头遮挡检测
'''
import cv2
import numpy as np



def occ_det(img):

    img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    blur_img = cv2.GaussianBlur(img_gray, (3, 3), 0)

    # sobel边缘检测
    grad_x = cv2.Sobel(blur_img, cv2.CV_64F, 1, 0)
    grad_y = cv2.Sobel(blur_img, cv2.CV_64F, 0, 1)
    # abs_grad_x = cv2.convertScaleAbs(grad_x)  # 转回uint8
    # abs_grad_y = cv2.convertScaleAbs(grad_y)
    # grad = cv2.addWeighted(abs_grad_x, 0.5, abs_grad_y, 0.5, 0)
    # cv2.imshow('img', grad)
    # cv2.waitKey(0)

    magnitude, angle = cv2.cartToPolar(grad_x, grad_y, angleInDegrees=True)
    _, max_val, _, _ = cv2.minMaxLoc(magnitude)
    retval, logoBinary = cv2.threshold(blur_img, 0.125*max_val, 255, cv2.THRESH_BINARY)

    # cv2.imshow('img', logoBinary)
    # cv2.waitKey(0)
    cv2.imwrite('img/binary.jpg',logoBinary)

    occ_rate = 1-(cv2.countNonZero(logoBinary)/logoBinary.size)
    print("画面遮挡率为：",occ_rate)

img = cv2.imread(r'img/6.jpg')
occ_det(img)


# 二值化，只适用于被遮挡部分为偏黑色的部分。缺点：夜晚全黑，会判全遮挡
# retval, logoBinary = cv2.threshold(blur_img,120,255,cv2.THRESH_OTSU)
# cv2.imshow('logoBinary', logoBinary)
# cv2.waitKey(0)
#
# contours, hierarchy = cv2.findContours(logoBinary,cv2.RETR_TREE ,cv2.CHAIN_APPROX_SIMPLE)
# contours_list = list(contours)
# contours_list_sorted = sorted(contours_list, key=lambda x:x.shape[0],reverse=True)
# mask = np.zeros_like(blur_img,dtype='u1')
# cv2.drawContours(mask,contours_list_sorted,0,color=(255, 255, 255),thickness=-1)
# cv2.imshow('mask',mask)
# cv2.waitKey(0)
