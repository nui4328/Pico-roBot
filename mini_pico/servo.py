from mymakers import *

s_close = 200  # ตั้งค่าหุบมืเข้า
s_open = s_close - 80  # ตั้งค่ากางฝ่ามืออก

s_down = 40   # ตั้งค่าแขนลง
s_up = s_down + 95     # ตั้งค่าแขนขึ้น

def servo_down_close():
    servo(14, s_down)
    time.sleep(0.4)
    servo(15, s_close)
    time.sleep(0.4)
    
def servo_down_open():
    servo(14,s_down)
    time.sleep(0.2)
    servo(15,s_open)
    time.sleep(0.2)

def servo_mission_big():
    servo(14, s_down)
    time.sleep(0.2)
    servo(15, s_close)
    time.sleep(0.2)
    
def servo_mission_small():
    servo(14, s_down-5)
    time.sleep(0.2)
    servo(15, s_close+20)
    time.sleep(0.2)
    
def servo_mission_down():
    servo(15, s_close)
    time.sleep(0.5)
    
def servo_mission():
    servo(15, s_close)
    time.sleep(0.5)
    for i in range(s_down, s_up):
        servo(14,i)
        time.sleep_ms(3)
        
def servo_end_mission():
    '''
    for i in range(s_up, s_down, -1):
        servo(14,i)
        time.sleep_ms(4)'''
    time.sleep(0.5)
    servo(15,s_open)
    time.sleep(0.5)
    for i in range(s_down, s_up):
        servo(14,i)
        time.sleep_ms(3)
        
def servo_end_missionL():
    Motor(0,40)
    time.sleep(0.2)
    Motor(0,0)
    time.sleep(0.2)
    
    for i in range(s_up, s_down, -1):
        servo(14,i)
        time.sleep_ms(4)
    time.sleep(0.5)
    servo(15,s_open)
    time.sleep(0.5)
    for i in range(s_down, s_up):
        servo(14,i)
        time.sleep_ms(3)    
    Motor(0,-40)
    time.sleep(0.2)
    Motor(0,0)
    
def servo_end_missionRb():
    Motor(40, -0)
    time.sleep(0.2)
    Motor(0,0)
    time.sleep(0.2)
    '''
    for i in range(s_up, s_down, -1):
        servo(14,i)
        time.sleep_ms(4)'''
    time.sleep(0.5)
    servo(15,s_open)
    time.sleep(0.5)
    for i in range(s_down, s_up):
        servo(14,i)
        time.sleep_ms(3)       
    Motor(-40, 0)
    time.sleep(0.2)
    Motor(0,0)
    
def servo_end_missionLb():
    Motor(0,45)
    time.sleep(0.2)
    Motor(0,0)
    time.sleep(0.2)
    '''
    for i in range(s_up, s_down, -1):
        servo(14,i)
        time.sleep_ms(4)'''
    time.sleep(0.5)
    servo(15,s_open)
    time.sleep(0.5)
    for i in range(s_down, s_up):
        servo(14,i)
        time.sleep_ms(3)    
    Motor(0,-45)
    time.sleep(0.2)
    Motor(0,0)    

def R():
    Motor(60, -0)
    time.sleep(0.2)
    Motor(0,0)
    time.sleep(0.2)

def L():
    Motor(0, 60)
    time.sleep(0.3)
    Motor(0,0)
    time.sleep(0.4)
    

        
    
#servo_mission_big()
#servo_mission_small()
#servo_end_missionL()
#servo_end_missionR()