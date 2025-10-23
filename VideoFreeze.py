'''
@Project ：test 
@File    ：VideoFreeze.py
@Author  ：yuk
@Date    ：2025/5/20 15:41 
description：帧差法，画面冻结检测
'''
import cv2
import numpy as np
import traceback
thresh = 10
def det_freeze(b_frame, c_frame):
    deviation = c_frame - b_frame
    bool_dva = deviation > thresh
    if bool_dva.sum() != 0:
        print('not freeze')
    return None

cap = cv2.VideoCapture(r'X:\zjt\DeepSORT_YOLOv5_Pytorch-master\testDir\cir1.mp4')



try:
    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if not ret:
            break
        frame_count += 1
        # 取第2帧作为起始帧（因为第一帧是黑的）
        if frame_count == 2:
            b_frame = frame
        # 每50帧比对一下
        if frame_count % 50 == 0:
            c_frame = frame
            det_freeze(b_frame, c_frame)
            b_frame = c_frame

except Exception as e:
    traceback.print_exc()