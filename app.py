import cv2
from img4console import *
import os
import time

cap = cv2.VideoCapture(0)

print("\033[?25l")

reset_screen = 100
counter = 0
while True:
    t_start = time.perf_counter()
    
    ret, frame = cap.read()
    if not ret:
        break
            
    cv2.imwrite('frame.jpg', frame)
    img_draw_ansi_escape("frame.jpg", pixel_step=10, cursor_in_home=True)
    
    fps = 1000 / ((time.perf_counter() - t_start) * 1000)
    
    print(fps, flush=True)
    os.system(f"title FPS: {fps:.1f}")


    counter+=1
    if reset_screen < counter:
        os.system("cls")
        counter=0
    #break

input()