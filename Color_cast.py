'''
@Project ：test 
@File    ：Color_cast.py
@Author  ：yuk
@Date    ：2025/4/8 17:27 
description：图像偏色检测
'''
import cv2
import numpy as np

# matrix = [
#         [0.412453,0.357580,0.180423],
#         [0.212671,0.715160,0.072169],             D65
#         [0.019334,0.119193,0.950227],
#         ]
Xn = 0.950456
Yn = 1.0
Zn = 1.088754
def color_cast_det(img):
    def liner_f(x):
        t = np.power(6/29, 3)
        b_idx = np.where(x > t)
        s_idx = np.where(x <= t)
        x[b_idx] = np.power(x[b_idx], (1/3))
        x[s_idx] = 1/3 * ((29/6) ** 2) * x[s_idx] + 4/29
        return x
    def gamma(x):
        t = 0.04045
        b_idx = np.where(x > t)
        s_idx = np.where(x <= t)
        x[b_idx] = np.power((x[b_idx]+0.055)/1.055, 2.4)
        x[s_idx] = x[s_idx] / 12.92
        return x

    img = img / 255
    RR, GG, BB = cv2.split(img)
    RR, GG, BB = gamma(RR), gamma(GG), gamma(BB)
    # RGB2XYZ
    X = 0.412453 * RR + 0.357580 * GG + 0.180423 * BB
    Y = 0.212671 * RR + 0.715160 * GG + 0.072169 * BB
    Z = 0.019334 * RR + 0.119193 * GG + 0.950227 * BB
    # print(X)
    # XYZ2Lab
    L = 116 * liner_f(Y/Yn) - 16
    a = 500.0 * (liner_f(X/Xn)-liner_f(Y/Yn))
    b = 200.0 * (liner_f(Y/Yn)-liner_f(Z/Zn))

    h, w, _ = img.shape
    da = a.sum() / (h * w)
    db = b.sum() / (h * w)
    msqA = np.sum(abs(a-da)) / (w * h)
    msqB = np.sum(abs(b-db)) / (w * h)
    # print(msqA)
    # print(msqB)
    import math

    result = math.sqrt(da * da + db * db) / math.sqrt(msqA * msqA + msqB * msqB)
    if result > 2:
        print('图像存在偏色')
    print("func1:d/m = %s" % result)

def func2():

    img = cv2.imread(r'img/13.jpg', cv2.IMREAD_COLOR)

    img = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l_channel, a_channel, b_channel = cv2.split(img)
    h, w, _ = img.shape
    da = a_channel.sum() / (h * w)-128
    db = b_channel.sum() / (h * w)-128
    # start 这个代码是有问题的，图片越大，耗时越高,ndarray广播机制直接算
    # histA = [0] * 256
    # histB = [0] * 256
    # for i in range(h):
    #     for j in range(w):
    #         ta = a_channel[i][j]
    #         tb = b_channel[i][j]
    #         histA[ta] += 1
    #         histB[tb] += 1
    # msqA = 0
    # msqB = 0
    # for y in range(256):
    #     msqA += float(abs(y - 128 - da)) * histA[y] / (w * h)
    #     msqB += float(abs(y - 128 - db)) * histB[y] / (w * h)
    # end

    msqA = np.sum(abs(a_channel - da)) / (w * h)
    msqB = np.sum(abs(b_channel - db)) / (w * h)
    print(msqA)
    print(msqB)
    import math

    result = math.sqrt(da * da + db * db) / (math.sqrt(msqA * msqA + msqB * msqB))
    print("func2:d/m = %s" % result)

if __name__ == '__main__':
    img = cv2.imread(r'img/19.jpg', cv2.IMREAD_COLOR)
    color_cast_det(img)
    # func2()