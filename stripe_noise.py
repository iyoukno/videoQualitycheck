'''
@Project ：test 
@File    ：stripe_noise.py
@Author  ：yuk
@Date    ：2025/5/26 17:51 
description：条纹干扰
'''

import cv2
import matplotlib.pyplot as plt
import numpy as np
from scipy.fftpack import dct, idct
# 从色度上来判断（效果不行）
# image = cv2.imread('img/tw2.jpg')

# 将图像从BGR转换到RGB
# image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#
# # 将图像从RGB转换到HSL
# image_hsl = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2HLS)
# h, s, l = cv2.split(image_hsl)
# 显示原始图像和HSL图像
# plt.figure(figsize=(10, 5))
#
# plt.subplot(1, 2, 1)
# plt.title('Original Image')
# plt.imshow(image_rgb)
# plt.axis('off')
#
# plt.subplot(1, 2, 2)
# plt.title('HSL Image')
# plt.imshow(h)
# plt.axis('off')
#
# plt.show()

# 2. 计算二维傅里叶变换
# f = np.fft.fft(h)
# fshift = np.fft.fftshift(f)
# magnitude_spectrum = 20 * np.log(np.abs(fshift) + 1)  # 对数尺度增强对比度
#
# # 3. 可视化原始图像和频谱
# plt.figure(figsize=(12, 6))
# plt.subplot(1, 2, 1), plt.imshow(image, cmap='gray'), plt.title('原始图像')
# plt.subplot(1, 2, 2), plt.imshow(magnitude_spectrum, cmap='gray'), plt.title('频谱图')
# plt.show()

# 二维DCT
# def dct_2d(image):
#     return dct(dct(image.T, norm='ortho').T, norm='ortho')
#
# def idct_2d(transformed_image):
#     return idct(idct(transformed_image.T, norm='ortho').T, norm='ortho')
#
# # 生成一个二维图像
# # image = np.random.rand(8, 8)
#
# # 进行DCT变换
# transformed_image = dct_2d(image)
#
# # 进行逆DCT变换
# reconstructed_image = idct_2d(transformed_image)
#
# # 打印结果
# print("Original Image:\n", image)
# print("Transformed Image (DCT):\n", transformed_image)
# print("Reconstructed Image (IDCT):\n", reconstructed_image)
#
# # 绘制结果
# plt.figure(figsize=(12, 6))
#
# plt.subplot(1, 3, 1)
# plt.imshow(image, cmap='gray')
# plt.title('Original Image')
#
# plt.subplot(1, 3, 2)
# plt.imshow(transformed_image, cmap='gray')
# plt.title('Transformed Image (DCT)')
#
# plt.subplot(1, 3, 3)
# plt.imshow(reconstructed_image, cmap='gray')
# plt.title('Reconstructed Image (IDCT)')

# 直方图统计的方式
# histogram, bin_edges = np.histogram(image_rgb, bins=256, range=(0, 255))
# histogram = histogram / histogram.max()  # 归一化直方图
# plt.figure()
# plt.title('Grayscale Histogram')
# plt.xlabel('Grayscale value')
# plt.ylabel('Pixels')
# plt.xlim([0, 255])
# plt.plot(histogram, color='black')
# plt.show()


from PIL import Image
import numpy as np
import warnings

def stripe_noise_det():
    T1 = 100  # 阈值1，通道行差
    T2 = 1000  # 阈值2，A通道差绝对和
    T3 = 1000  # 阈值3，AB通道绝对和
    # 算法来源，论文http://www.doc88.com/p-2572496212147.html
    warnings.filterwarnings("ignore")
    # demo=Image.open("img//tw1.jpg")
    # im=np.array(demo.convert('L'))#
    demo = cv2.imread('img/tw1.jpg')
    im = cv2.cvtColor(demo, cv2.COLOR_BGR2GRAY)
    print(im.shape)
    print(im.dtype)
    r, g, b = cv2.split(demo)
    # gm=demo.convert('L')
    # plt.subplot(2,2,1)
    # plt.imshow(gm,cmap='gray'),plt.axis('off')
    # plt.subplot(2,2,2)
    # plt.imshow(r,cmap='gray'),plt.axis('off')
    # plt.subplot(2,2,3)
    # plt.imshow(g,cmap='gray'),plt.axis('off')
    # plt.subplot(2,2,4)
    # plt.imshow(b,cmap='gray'),plt.axis('off')
    # plt.show()
    rm = np.array(r)
    gm = np.array(g)
    bm = np.array(b)
    height = im.shape[0]  # 尺寸
    width = im.shape[1]
    midimg = [im, rm, gm, bm]
    count = 0
    for i in range(4):
        mid = midimg[i]
        n = 0
        while (1):
            if n + 3 >= height:
                break
            for j in range(6, width - 6, 1):
                grA = mid[n][j]
                grB = mid[n + 3][j]
                if abs(grA - grB) > T1:
                    L1 = 0
                    L2 = 0
                    for k in range(j - 6, j + 6, 1):
                        L1 += abs(mid[n][k] - grA)
                        L2 += abs(mid[n][k] - mid[n + 3][k])
                        # print(L1)
                        # print(L2)
                        # print("-----")
                        if L1 < T2 and L2 > T3:
                            count += 1
            n += 10
    # print(count)
    sum = (height - 3) * 4 * (width - 12)
    # print(count/sum)
    res = round(count / sum, 5)  # 保留3位小数
    print(str(res * 100) + "%")

    if res * 100 > 17:
        print('该画面可能存在条纹干扰')

stripe_noise_det()