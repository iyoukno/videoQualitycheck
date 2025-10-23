'''
@Project ：test 
@File    ：contrast.py
@Author  ：yuk
@Date    ：2025/4/15 14:13 
description：
'''
import cv2
import numpy as np


# def contrast(img0):
#     img1 = cv2.cvtColor(img0, cv2.COLOR_BGR2GRAY)  # 彩色转为灰度图片
#     # img1 = img1 / 255
#     m, n = img1.shape
#     # 图片矩阵向外扩展一个像素
#     img1_ext = cv2.copyMakeBorder(img1, 1, 1, 1, 1, cv2.BORDER_REPLICATE)
#     rows_ext, cols_ext = img1_ext.shape
#     b = 0.0
#     for i in range(1, rows_ext - 1):
#         for j in range(1, cols_ext - 1):
#             b += ((img1_ext[i, j] - img1_ext[i, j + 1]) ** 2 + (img1_ext[i, j] - img1_ext[i, j - 1]) ** 2 +
#                   (img1_ext[i, j] - img1_ext[i + 1, j]) ** 2 + (img1_ext[i, j] - img1_ext[i - 1, j]) ** 2)
#
#     cg = b / (4 * (m - 2) * (n - 2) + 3 * (2 * (m - 2) + 2 * (n - 2)) + 2 * 4)  # 对应上面48的计算公式
#     print(cg)



def calculate_contrast(image):
    # 将图像转换为灰度图
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # # 计算直方图
    # hist = cv2.calcHist([gray], [0], None, [256], [0, 256])
    #
    # # 计算灰度值的均值和标准差
    # mean = np.sum(hist * np.arange(256)) / np.sum(hist)
    # variance = np.sum(hist * (np.arange(256) - mean) ** 2) / np.sum(hist)
    # std_dev = np.sqrt(variance)
    std_dev = gray.std()

    return std_dev


def detect_contrast_anomaly(image, low_threshold, high_threshold):
    contrast = calculate_contrast(image)

    if contrast < low_threshold or contrast > high_threshold:
        return True, contrast
    else:
        return False, contrast




if __name__ == '__main__':
    img = cv2.imread('img/9.jpg')
    # 设定阈值
    low_threshold = 10
    high_threshold = 100

    # 检测对比度异常
    is_anomaly, contrast_value = detect_contrast_anomaly(img, low_threshold, high_threshold)

    print(f"Is anomaly: {is_anomaly}, Contrast value: {contrast_value}")