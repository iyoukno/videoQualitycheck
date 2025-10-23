'''
@Project ：test 
@File    ：video_quality_test.py
@Author  ：yuk
@Date    ：2025/6/3 16:40 
description：
'''
import cv2
import traceback
from Color_cast import color_cast_det

cap = cv2.VideoCapture(r'X:\zjt\DeepSORT_YOLOv5_Pytorch-master\testDir\cir1.mp4')

try:
    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if not ret:
            break


        frame_count += 1
        # 一些需要两帧的方法
        # # 取第2帧作为起始帧（因为第一帧是黑的）
        # if frame_count == 2:
        #     b_frame = frame
        # # 每100帧测试一下
        # if frame_count % 100 == 0:
        #     c_frame = frame
        #     color_cast_det(b_frame, c_frame)
        #     b_frame = c_frame

        # 只需要一帧的方法
        if frame_count % 100 == 0:
            color_cast_det(frame)
except Exception as e:
    traceback.print_exc()