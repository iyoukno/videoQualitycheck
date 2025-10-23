'''
@Project ：test 
@File    ：Scene_Change.py
@Author  ：yuk
@Date    ：2025/5/27 16:44 
description：场景的变化
'''

import cv2
from skimage.metrics import structural_similarity as ssim
import traceback

def ischange(b_frame, c_frame):
    s = ssim(b_frame, c_frame)
    return s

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
            s = ischange(b_frame, c_frame)
            b_frame = c_frame
            if s <0.8:
                print('画面场景可能存在变动')
            if s < 0.3:
                print('场景发生剧变')
            print('SSIM值：', s)

except Exception as e:
    traceback.print_exc()
    # print('Error: Could not open video.')