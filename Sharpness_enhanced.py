'''
@Project ：test 
@File    ：Sharpness——enhanced.py
@Author  ：yuk
@Date    ：2025/5/26 11:27 
description：非生成方式提高图像的清晰度
'''

import cv2
import numpy as np


# def high_reserve(img, ksize, sigm):
#     img = img * 1.0
#     gauss_out = cv2.GaussianBlur(img, (ksize, ksize), sigm)
#     img_out = img - gauss_out + 128
#     img_out = img_out / 255.0
#     # 饱和处理
#     mask_1 = img_out < 0
#     mask_2 = img_out > 1
#     img_out = img_out * (1 - mask_1)
#     img_out = img_out * (1 - mask_2) + mask_2
#     return img_out
#
#
# def usm(img, number):
#     blur_img = cv2.GaussianBlur(img, (0, 0), number)
#     usm = cv2.addWeighted(img, 1.5, blur_img, -0.5, 0)
#
#     return usm
#
#
# def Overlay(target, blend):
#     mask = blend < 0.5
#     img = 2 * target * blend * mask + (1 - mask) * (1 - 2 * (1 - target) * (1 - blend))
#     return img
#
#
# img = cv2.imread(r'img/mohu4.jpg')
# img_gas = cv2.GaussianBlur(img, (3, 3), 1.5)
# # img = cv2.resize(img,(640,480))
# # print(img.shape)
# high = high_reserve(img_gas, 11, 5)
# usm1 = usm(high, 11)
# add = (Overlay(img_gas / 255, usm1) * 255).astype(np.uint8)
#
# cv2.imshow("de_blur", add)
# cv2.imshow("img_gas", img_gas)
# # add=cv2.medianBlur((add*255).astype(np.uint8),3)
# # cv2.imwrite(r"E:\PS\R-C (1).jpg",add)
# cv2.waitKey(0)

import cv2 as cv
import numpy as np
#USM锐化增强方法(Unsharpen Mask)
#先对原图高斯模糊，用原图减去系数x高斯模糊的图像
#再把值Scale到0~255的RGB像素范围
#优点：可以去除一些细小细节的干扰和噪声，比卷积更真实
#（原图像-w*高斯模糊）/（1-w）；w表示权重（0.1~0.9），默认0.6
src = cv.imread("img/mohu4.jpg")
# cv.imshow("input", src)

# sigma = 5、15、25
blur_img = cv.GaussianBlur(src, (0, 0), 5)
usm = cv.addWeighted(src, 1.5, blur_img, -0.5, 0)
#cv.addWeighted(图1,权重1, 图2, 权重2, gamma修正系数, dst可选参数, dtype可选参数)
cv.imshow("mask image", usm)

h, w = src.shape[:2]
result = np.zeros([h, w*2, 3], dtype=src.dtype)
result[0:h,0:w,:] = src
result[0:h,w:2*w,:] = usm
cv.putText(result, "original image", (10, 30), cv.FONT_ITALIC, 1.0, (0, 0, 255), 2)
cv.putText(result, "sharpen image", (w+10, 30), cv.FONT_ITALIC, 1.0, (0, 0, 255), 2)
#cv.putText(图像名，标题，（x坐标，y坐标），字体，字的大小，颜色，字的粗细）
cv.imshow("sharpen_image", result)

cv.waitKey(0)
cv.destroyAllWindows()


# laplacian 锐化增强
# import matplotlib.pyplot as plt
# def lap(img, kernel):
#     des_8U = cv2.filter2D(img, -1, kernel=kernel, borderType=cv2.BORDER_DEFAULT)
#     des_16S = cv2.filter2D(img, ddepth=cv2.CV_16SC1, kernel=kernel, borderType=cv2.BORDER_DEFAULT)
#
#     g = img - des_16S
#     g[g < 0] = 0
#     g[g > 255] = 255
#
#     plt.figure(figsize=(10, 14))
#
#     # origin, des_8U, des_16S, filtered
#     plt.subplot(221)
#     plt.imshow(img, cmap='gray')
#     plt.title('origin')
#
#     plt.subplot(222)
#     plt.imshow(des_8U, cmap='gray')
#     plt.title('des-8U')
#
#     plt.subplot(223)
#     plt.imshow(des_16S, cmap='gray')
#     plt.title('des-16S')
#
#     plt.subplot(224)
#     plt.imshow(g, cmap='gray')
#     plt.title('g')
#     plt.show()
#
#
# img = cv.imread('img/mohu4.jpg', cv2.IMREAD_GRAYSCALE)
# kernel1 = np.asarray([[0, 1, 0],
#                       [1, -4, 1],
#                       [0, 1, 0]])
#
# kernel2 = np.asarray([[1, 1, 1],
#                       [1, -8, 1],
#                       [1, 1, 1]])
#
# lap(img, kernel2)