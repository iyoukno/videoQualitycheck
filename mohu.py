'''
@Project ：test 
@File    ：mohu.py
@Author  ：yuk
@Date    ：2024/2/6 17:01 
description：画面模糊检测(也就是对比度异常检测) 参考：https://cloud.tencent.com/developer/article/2358195 中的第十点
'''

import cv2
path = r'img/mohu4.jpg'
img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
h, w = img.shape[:2]


# 参考：https://www.cnblogs.com/wqvbjhc/p/3769011.html
# 此方法可行
def fun1():
    # 将img划分为m*n个区域
    m = 8
    n = 8
    row_r = h // m
    col_r = w // n
    print(row_r,col_r)

    global_ctr = 0
    for row in range(m):
        # print(row * row_r)
        # print((row + 1) * row_r)
        for col in range(n):
            # print(col * col_r)
            # print((col+1) * col_r)
            s_r_piex = row * row_r
            e_r_piex = (row+1) * row_r
            s_c_piex = col * col_r
            e_c_piex = (col+1) * col_r
            crop_img = img[s_r_piex:e_r_piex, s_c_piex:e_c_piex]
            # cv2.imshow('crop_img', crop_img)
            # cv2.waitKey(0)
            # 算对比度
            ctr = (crop_img.max() - crop_img.min()) / crop_img.max()
            global_ctr = global_ctr + ctr

    avg_global_ctr = global_ctr / (m*n)
    print('模糊率：',1-avg_global_ctr)
    return 1-avg_global_ctr

def fun2():
    # 利用Laplacian得出梯度变化图，核心思想就是模糊的图片边界不清晰，方差小，正常图片清晰，方差大（fun1也是这个思路），效果一般

    imageVar = cv2.Laplacian(img, cv2.CV_64F).var()
    # print(imageVar)
    if imageVar > 50:
        print("清晰")
    else:
        print("模糊")


if __name__ == '__main__':
    blur = fun1()
    if blur > 0.2:
        print('模糊')
    # fun2()
