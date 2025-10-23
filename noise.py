'''
@Project ：test 
@File    ：noise.py
@Author  ：yuk
@Date    ：2025/5/16 17:29 
description：图像噪声干扰检测
'''

import cv2
import numpy as np
import matplotlib.pyplot as plt

def detect_noise(image_path):
    # 1. 读取图像并预处理
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError("图像加载失败，请检查路径")

    # 2. 计算二维傅里叶变换
    f = np.fft.fft2(image)
    fshift = np.fft.fftshift(f)
    magnitude_spectrum = 20 * np.log(np.abs(fshift) + 1)  # 对数尺度增强对比度

    # 3. 可视化原始图像和频谱
    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1), plt.imshow(image, cmap='gray'), plt.title('原始图像')
    plt.subplot(1, 2, 2), plt.imshow(magnitude_spectrum, cmap='gray'), plt.title('频谱图')
    plt.show()

    # 4. 分析频谱图，噪声点越多的，低频的部分就越少

    noise_arg = np.std(magnitude_spectrum)  # 计算噪声水平

    print(f"检测到的噪声水平（方差）: {noise_arg:.2f}")
    if noise_arg < 17:
        print('图像含有噪点')

    # i = 0
    # for row in range(rows):
    #     for col in range(cols):
    #         if magnitude_spectrum[row][col] < 200:
    #             i += 1
    # print(i / magnitude_spectrum.size) 这个方法不行，耗时高，不准确
    return noise_arg

image_path = "img/16.jpg"
detect_noise(image_path)
