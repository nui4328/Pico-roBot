
from machine import Pin, SPI, ADC, PWM, I2C
import time
import EEPROM_CAT24C32 

adc26 = ADC(Pin(26))
adc27 = ADC(Pin(27))
adc28 = ADC(Pin(28))

sda=Pin(16)
scl=Pin(17)
i2c=I2C(0,sda=sda, scl=scl, freq=400000)
i2caddr=80 
eeprom = EEPROM_CAT24C32.CAT24C32(i2c,i2caddr)
 
sl_motor = 20

def bz(tm):
    bz = Pin(21, Pin.OUT)
    bz.value(1)
    time.sleep(tm)
    bz.value(0)
    time.sleep(0.1)

def grb(g, r, b):
    led_g = Pin(12, Pin.OUT)
    led_r = Pin(10, Pin.OUT)
    led_b = Pin(11, Pin.OUT)
    led_g.value(g),led_r.value(r),led_b.value(b)

def grb_pwm( g, r, b):
    g = g*655
    r = r*655
    b = b*655
    led_g = PWM(Pin(12))
    led_g.freq(1000)
    led_r = PWM(Pin(10))
    led_r.freq(1000)
    led_b = PWM(Pin(11))
    led_b.freq(1000)
    
    led_g.duty_u16(g)
    led_r.duty_u16(r)
    led_b.duty_u16(b)
'''    
def sw():
    sw = Pin(9, Pin.IN)
    bz(0.2)
    bz(0.2)
    grb(0, 0, 0)
    num_led = 0
    while sw.value() == 1:
        
        print( adc26.read_u16(), adc27.read_u16(), '',chip.read(0), chip.read(1), chip.read(2), chip.read(3), chip.read(4), chip.read(5))
        print('min_eep adc0-5 :',eep_min_adc0, eep_min_adc1, eep_min_adc2, eep_min_adc3, eep_min_adc4, eep_min_adc5)
        print('max_eep adc0-5 :',eep_max_adc0, eep_max_adc1, eep_max_adc2, eep_max_adc3, eep_max_adc4, eep_max_adc5)
        print('min_eep 26 -27 :',epp_min_adc26, epp_min_adc27)
        print('max_eep 26 -27 :',epp_max_adc26, epp_max_adc27)
        print('error_F :',read_line_F(), 'error_B :',read_line_B())

        time.sleep(0.2)
        if num_led == 0:
            grb(1, 0, 0)
            num_led = 1
        elif num_led == 1:
            grb(0, 1, 0)
            num_led = 2
        else:
            grb(0, 0, 1)
            num_led = 0
    bz(0.5)
    grb(0, 0, 0)
'''
def sw():
    sw = Pin(9, Pin.IN)
    bz(0.2)
    bz(0.2)
    grb(0, 0, 0)
    num_led = 0
    start_time = None
    
    while True:
        if sw.value() == 1:  # ปุ่มไม่ถูกกด
            start_time = None  # รีเซ็ตเวลาการกด
            print(adc26.read_u16(), adc27.read_u16(), '', chip.read(0), chip.read(1), chip.read(2), chip.read(3), chip.read(4), chip.read(5))
            print('min_eep adc0-5 :', eep_min_adc0, eep_min_adc1, eep_min_adc2, eep_min_adc3, eep_min_adc4, eep_min_adc5)
            print('max_eep adc0-5 :', eep_max_adc0, eep_max_adc1, eep_max_adc2, eep_max_adc3, eep_max_adc4, eep_max_adc5)
            print('min_eep 26 -27 :', epp_min_adc26, epp_min_adc27)
            print('max_eep 26 -27 :', epp_max_adc26, epp_max_adc27)
            print('error_F :', read_line_F(), 'error_B :', read_line_B())

            time.sleep(0.2)
            if num_led == 0:
                grb(1, 0, 0)  # แดง
                num_led = 1
            elif num_led == 1:
                grb(0, 1, 0)  # เขียว
                num_led = 2
            else:
                grb(0, 0, 1)  # น้ำเงิน
                num_led = 0
        else:  # ปุ่มถูกกด (active-low)
            if start_time is None:
                start_time = time.ticks_ms()  # เริ่มจับเวลาเมื่อกดปุ่ม
            elif time.ticks_diff(time.ticks_ms(), start_time) >= 3000:  # กดค้าง 3 วินาที
                cal_sensor(15, 15, 60)  # เรียก calibrate
                bz(0.5)  # เสียงยืนยัน
                start_time = None  # รีเซ็ตเวลาเพื่อกลับไปวนลูป
            time.sleep(0.01)  # ดีเลย์เล็กน้อยเพื่อลดการใช้ CPU
            if sw.value() == 1 and start_time is not None and time.ticks_diff(time.ticks_ms(), start_time) < 3000:  # ปล่อยปุ่มก่อน 3 วินาที
                bz(0.5)
                grb(0, 0, 0)
                break  # ออกจากฟังก์ชัน
def MAP(x, in_min, in_max, out_min, out_max):
    return int((x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)

def servo(pin_s, deegree):
    s14 = PWM(Pin(14))
    s14.freq(50)
    s15 = PWM(Pin(15))
    s15.freq(50)
    dg = MAP(deegree, 0, 180, 2000, 8000)

    if pin_s == 14:
        s14.duty_u16(dg)
    if pin_s == 15:
        s15.duty_u16(dg)
   
IN1 = Pin(6, Pin.OUT)
IN2= Pin(8, Pin.OUT)
PWMA = PWM(Pin(7))
PWMA.freq(1000)

IN3 = Pin(18, Pin.OUT)
IN4= Pin(19, Pin.OUT)
PWMB = PWM(Pin(22))  
PWMB.freq(1000)

def Motor(sl,sr):
    if sl > 100:
        sl = 100
    if sl < -100:
        sl = -100
        
    if sr > 100:
        sr = 100
    if sr < -100:
        sr = -100
    
    spl = sl*655
    spr = sr*655        
    
    if spr>0:
        IN3.value(1)
        IN4.value(0)
        PWMB.duty_u16(spr)
    elif spr<0:
        IN3.value(0)
        IN4.value(1)
        PWMB.duty_u16(-spr)
    else:
        IN3.value(0)
        IN4.value(0)
        PWMB.duty_u16(spr)
        
    if spl>0:
        IN1.value(1)
        IN2.value(0)
        PWMA.duty_u16(spl)
    elif spl<0:
        IN1.value(0)
        IN2.value(1)
        PWMA.duty_u16(-spl)
    else:
        IN1.value(0)
        IN2.value(0)
        PWMA.duty_u16(spl)
        
class chip3008:
    def __init__(self, spi, cs, ref_voltage=3.3):      
        self.cs = cs
        self.cs.value(1) # ncs on
        self._spi = spi
        self._out_buf = bytearray(3)
        self._out_buf[0] = 0x01
        self._in_buf = bytearray(3)
        self._ref_voltage = ref_voltage

    def reference_voltage(self) -> float:        
        return self._ref_voltage

    def read(self, pin, is_differential=False):     
        self.cs.value(0) # select
        self._out_buf[1] = ((not is_differential) << 7) | (pin << 4)
        self._spi.write_readinto(self._out_buf, self._in_buf)
        self.cs.value(1) # turn off
        return ((self._in_buf[1] & 0x03) << 8) | self._in_buf[2]    


spi = SPI(0, sck=Pin(2),mosi=Pin(3),miso=Pin(4), baudrate=15200)
cs = Pin(13, Pin.OUT)
cs.value(1) # disable chip at start

chip = chip3008(spi, cs)
#chip.read(0)  อ่านค่า
'''
while True:       
    print(chip.read(0), chip.read(1), chip.read(2), chip.read(3), chip.read(4), chip.read(5), chip.read(6), chip.read(7) )
    sleep_ms(10)
'''

adc26_read = []
adc27_read = []
chip_read0 = []
chip_read1 = []
chip_read2 = []
chip_read3 = []
chip_read4 = []
chip_read5 = []

ep_min_adc0 = []
ep_min_adc1 = []
ep_min_adc2 = []
ep_min_adc3 = []
ep_min_adc4 = []
ep_min_adc5 = []

ep_min_adc26 = []
ep_min_adc27 = []

def cal_sensor(ml, mr, num_val):
    bz(0.2)
    while len(adc26_read) <= num_val: 
        Motor(ml, -mr)       
        adc26_read.append(adc26.read_u16())
        adc27_read.append(adc27.read_u16())
        chip_read0.append(chip.read(0))
        chip_read1.append(chip.read(1))
        chip_read2.append(chip.read(2))
        chip_read3.append(chip.read(3))
        chip_read4.append(chip.read(4))
        chip_read5.append(chip.read(5))         
        time.sleep_ms(5)
    while len(adc26_read) <= num_val*3: 
        Motor(-ml, mr)       
        adc26_read.append(adc26.read_u16())
        adc27_read.append(adc27.read_u16())
        chip_read0.append(chip.read(0))
        chip_read1.append(chip.read(1))
        chip_read2.append(chip.read(2))
        chip_read3.append(chip.read(3))
        chip_read4.append(chip.read(4))
        chip_read5.append(chip.read(5))         
        time.sleep_ms(5)
    while len(adc26_read) <= num_val*4.4: 
        Motor(ml, -mr)       
        adc26_read.append(adc26.read_u16())
        adc27_read.append(adc27.read_u16())
        chip_read0.append(chip.read(0))
        chip_read1.append(chip.read(1))
        chip_read2.append(chip.read(2))
        chip_read3.append(chip.read(3))
        chip_read4.append(chip.read(4))
        chip_read5.append(chip.read(5))         
        time.sleep_ms(5)    
     
    Motor(0,0)
    time.sleep(0.5)
    
    min_adc0 = min(chip_read0)
    min_adc1 = min(chip_read1)
    min_adc2 = min(chip_read2)
    min_adc3 = min(chip_read3)
    min_adc4 = min(chip_read4)
    min_adc5 = min(chip_read5)
    
    max_adc0 = max(chip_read0)
    max_adc1 = max(chip_read1)
    max_adc2 = max(chip_read2)
    max_adc3 = max(chip_read3)
    max_adc4 = max(chip_read4)
    max_adc5 = max(chip_read5)
    
    #min_adc0 = []
    if min_adc0 >= 100:
        eeprom.write(2, str(min_adc0))
    else:
        min_adc0 = "".join(["0",str(min_adc0)])
        eeprom.write(2, min_adc0)
    if min_adc1 >= 100:
        eeprom.write(10, str(min_adc1))
    else:
        min_adc1 = "".join(["0",str(min_adc1)])
        eeprom.write(10, min_adc1)
    if min_adc2 >= 100:
        eeprom.write(20, str(min_adc2))
    else:
        min_adc2 = "".join(["0",str(min_adc2)])
        eeprom.write(20, min_adc2)
    if min_adc3 >= 100:
        eeprom.write(30, str(min_adc3))
    else:
        min_adc3 = "".join(["0",str(min_adc3)])
        eeprom.write(30, min_adc3)
    if min_adc4 >= 100:
        eeprom.write(40, str(min_adc4))
    else:
        min_adc4 = "".join(["0",str(min_adc4)])
        eeprom.write(40, min_adc4)
    if min_adc5 >= 100:
        eeprom.write(50, str(min_adc5))
    else:
        min_adc5 = "".join(["0",str(min_adc5)])
        eeprom.write(50, min_adc5)
    
    eep_min_adc0 = eeprom.read(2, 3).decode('utf-8')
    eep_min_adc1 = eeprom.read(10, 3).decode('utf-8')
    eep_min_adc2 = eeprom.read(20, 3).decode('utf-8')
    eep_min_adc3 = eeprom.read(30, 3).decode('utf-8')
    eep_min_adc4 = eeprom.read(40, 3).decode('utf-8')
    eep_min_adc5 = eeprom.read(50, 3).decode('utf-8')
    #########################################################
    eeprom.write(5, str(max_adc0))
    eeprom.write(15, str(max_adc1))
    eeprom.write(25, str(max_adc2))
    eeprom.write(35, str(max_adc3))
    eeprom.write(45, str(max_adc4))
    eeprom.write(55, str(max_adc5))
    
    eep_max_adc0 = eeprom.read(5, 3).decode('utf-8')
    eep_max_adc1 = eeprom.read(15, 3).decode('utf-8')
    eep_max_adc2 = eeprom.read(25, 3).decode('utf-8')
    eep_max_adc3 = eeprom.read(35, 3).decode('utf-8')
    eep_max_adc4 = eeprom.read(45, 3).decode('utf-8')
    eep_max_adc5 = eeprom.read(55, 3).decode('utf-8')
    ##########################################################
    
    min_adc26 = min(adc26_read)
    min_adc27 = min(adc27_read)
    
    max_adc26 = max(adc26_read)
    max_adc27 = max(adc27_read)
    
    if min_adc26 >= 10000:
        eeprom.write(60, str(min_adc26))
    else:
        min_adc26 = "".join(["0",str(min_adc26 )])
        eeprom.write(60, min_adc26 )
    if min_adc27 >= 10000:
        eeprom.write(70, str(min_adc27))
    else:
        min_adc27 = "".join(["0",str(min_adc27 )])
        eeprom.write(70, min_adc27 )
        
    eeprom.write(65, str(max_adc26))
    eeprom.write(75, str(max_adc27))
    
    epp_min_adc26 = eeprom.read(60, 5).decode('utf-8')
    epp_max_adc26 = eeprom.read(65, 5).decode('utf-8')
    epp_min_adc27 = eeprom.read(70, 5).decode('utf-8')
    epp_max_adc27 = eeprom.read(75, 5).decode('utf-8')    
    
    time.sleep(0.5)

    bz(0.4)
    print(min_adc0, min_adc1,min_adc2, min_adc3,min_adc4, min_adc5)
    #print(eep_min_adc0, eep_min_adc1, eep_min_adc2, eep_min_adc3, eep_min_adc4, eep_min_adc5)
    print(max_adc0, max_adc1,max_adc2, max_adc3,max_adc4, max_adc5)
    #print(eep_max_adc0, eep_max_adc1, eep_max_adc2, eep_max_adc3, eep_max_adc4, eep_max_adc5)
    print(min_adc26, max_adc26)
    print(min_adc27, max_adc27)
    #print(abs(int(epp_min_adc26)), epp_max_adc26, epp_min_adc27, epp_max_adc27)
    
    
#cal_sensor(0, 0, 10)

eep_min_adc0 = abs(int(eeprom.read(2, 3).decode('utf-8')))
eep_min_adc1 = abs(int(eeprom.read(10, 3).decode('utf-8')))
eep_min_adc2 = abs(int(eeprom.read(20, 3).decode('utf-8')))
eep_min_adc3 = abs(int(eeprom.read(30, 3).decode('utf-8')))
eep_min_adc4 = abs(int(eeprom.read(40, 3).decode('utf-8')))
eep_min_adc5 = abs(int(eeprom.read(50, 3).decode('utf-8')))
#print('   ')
#print(eep_min_adc0, eep_min_adc1, eep_min_adc2, eep_min_adc3, eep_min_adc4, eep_min_adc5)

eep_max_adc0 = int(eeprom.read(5, 3).decode('utf-8'))
eep_max_adc1 = int(eeprom.read(15, 3).decode('utf-8'))
eep_max_adc2 = int(eeprom.read(25, 3).decode('utf-8'))
eep_max_adc3 = int(eeprom.read(35, 3).decode('utf-8'))
eep_max_adc4 = int(eeprom.read(45, 3).decode('utf-8'))
eep_max_adc5 = int(eeprom.read(55, 3).decode('utf-8'))
#print(eep_max_adc0, eep_max_adc1,eep_max_adc2,eep_max_adc3,eep_max_adc4,eep_max_adc5)

epp_min_adc26 = abs(int(eeprom.read(60, 5).decode('utf-8')))
epp_max_adc26 = int(eeprom.read(65, 5).decode('utf-8'))
epp_min_adc27 = abs(int(eeprom.read(70, 5).decode('utf-8')))
epp_max_adc27 = int(eeprom.read(75, 5).decode('utf-8'))
#print(epp_min_adc26, epp_max_adc26)
#print(epp_min_adc27, epp_max_adc27)


def read_line_F():
    error_R = MAP(adc27.read_u16(), epp_min_adc27, epp_max_adc27, 0, 30)
    error_L = MAP(adc26.read_u16(), epp_min_adc26, epp_max_adc26, 0, 30)
    error = error_R - error_L
    #print(adc26.read_u16(), epp_min_adc26, epp_max_adc26, error_L,adc27.read_u16(), epp_min_adc27, epp_max_adc27, error_R)
    return error


def read_line_B():    
    error_R = MAP(chip.read(5), eep_min_adc5, eep_max_adc5, 0, 20)
    error_L = MAP(chip.read(4), eep_min_adc4, eep_max_adc4, 0, 20)
    error = error_R - error_L
    #print(adc27.read_u16(), epp_min_adc27, epp_max_adc27, error_R)
    #print(adc26.read_u16(), epp_min_adc26, epp_max_adc26, error_L)
    return error
 
def pid_F(ml, mr, kp, kd):
    while True:
        I = 0
        previous_I = 0
        previous_error = 0
        P = read_line_F()
        I = I + previous_I
        D = read_line_F() - previous_error             
        previous_I=I
        previous_error=read_line_F()                           
        PID_value = int ((kp*P) + (0.00012*I) + (kd*D)) 
        Motor(ml + PID_value, mr - PID_value)

def pid_B(ml, mr, kp, kd):
    while True:
        I = 0
        previous_I = 0
        previous_error = 0
        P = read_line_B()
        I = I + previous_I
        D = read_line_B() - previous_error             
        previous_I=I
        previous_error=read_line_B()                           
        PID_value = int ((kp*P) + (0.00012*I) + (kd*D)) 
        Motor(-(ml + PID_value), -(mr - PID_value))
        
def md_adc(ch):
    if ch == 0:        
        return (eep_min_adc0 + eep_max_adc0)/2
    elif ch == 1:        
        return (eep_min_adc1 + eep_max_adc1)/2
    elif ch == 2:        
        return (eep_min_adc2 + eep_max_adc2)/2
    elif ch == 3:        
        return (eep_min_adc3 + eep_max_adc3)/2
    elif ch == 4:        
        return (eep_min_adc4 + eep_max_adc4)/2
    elif ch == 5:        
        return (eep_min_adc5 + eep_max_adc5)/2
    elif ch == 26:        
        return (epp_min_adc26 + epp_max_adc26)/2
    elif ch == 27:        
        return (epp_min_adc27 + epp_max_adc27)/2
    
#print(md_adc(0), md_adc(1),md_adc(2), md_adc(3),md_adc(4), md_adc(5),md_adc(26), md_adc(27))

num_led_fw = []
def fline(ml, mr, kp, ncf, splr, pw_turn, ofset):    
    num_led_fw.append(1)
    if len(num_led_fw) == 1:
        grb(1, 0, 0)
    elif len(num_led_fw) == 2:
        grb(0, 1, 0)
    elif len(num_led_fw) == 3:
        grb(0, 0, 1)
        num_led_fw.clear()
    while True:
        I = 0.0
        previous_I = 0.0
        previous_error = 0.0
        P = read_line_F()
        I = I + previous_I
        D = read_line_F() - previous_error             
        previous_I=I
        previous_error=read_line_F()                           
        PID_value = int ((kp*P) + (0.00012*I) + (0.2*D)) 
        Motor(ml + PID_value, mr - PID_value)
            
        if chip.read(0) < md_adc(0)-100 or chip.read(1) < md_adc(1)-100:               
            break
    if ncf == 'c':
        if splr == 'p':
            while True:
                I = 0.0
                previous_I = 0.0
                previous_error = 0.0
                P = read_line_F()
                I = I + previous_I
                D = read_line_F() - previous_error             
                previous_I=I
                previous_error=read_line_F()                           
                PID_value = int ((0.3*P) + (0.00012*I) + (0.1*D)) 
                Motor(ml + PID_value, mr - PID_value)
                
                if chip.read(2) < md_adc(2)-100 or chip.read(3) < md_adc(3)-100:               
                    break
        else:
            Motor(-sl_motor,-sl_motor)
            time.sleep_ms(30)
            while True:
                I = 0.0
                previous_I = 0.0
                previous_error = 0.0
                P = read_line_F()
                I = I + previous_I
                D = read_line_F() - previous_error             
                previous_I=I
                previous_error=read_line_F()                           
                PID_value = int ((0.3*P) + (0.00012*I) + (0.1*D)) 
                Motor(sl_motor + PID_value, sl_motor - PID_value)
                
                if chip.read(2) < md_adc(2)-100 or chip.read(3) < md_adc(3)-100:               
                    break
    elif ncf == 'f':
        if splr == 'p':
            while True:
                I = 0.0
                previous_I = 0.0
                previous_error = 0.0
                P = read_line_F()
                I = I + previous_I
                D = read_line_F() - previous_error             
                previous_I=I
                previous_error=read_line_F()                           
                PID_value = int ((kp*P) + (0.00012*I) + (0.2*D)) 
                Motor(ml + PID_value, mr - PID_value)
                
                if chip.read(0) <= md_adc(0) or chip.read(1) <= md_adc(1):               
                    break
            while True:
                Motor(ml, mr)
                if chip.read(0) <= md_adc(0) or chip.read(1) <= md_adc(1):               
                    break 
          
    else:
        Motor(0,0)   

    if splr == 'l':
        if ncf == 'f':
            while chip.read(1) < md_adc(1):
                Motor(sl_motor, sl_motor)
            time.sleep_ms(30)
            Motor(-sl_motor, -sl_motor)
            time.sleep_ms(20)
            while chip.read(1) > md_adc(1):
                Motor(-15, pw_turn)
            time.sleep_ms(10)
            while chip.read(1) < md_adc(1):
                Motor(-15, pw_turn)
            time.sleep_ms(10)
            while adc27.read_u16() < md_adc(27)-200:
                Motor(-15, pw_turn)
            time.sleep_ms(10)
            Motor(15, -pw_turn)
            time.sleep_ms(ofset)
            Motor(0, 0)
            time.sleep_ms(10)
        else:
            Motor(-sl_motor, -sl_motor)
            time.sleep_ms(40)
            while chip.read(1) > md_adc(1):
                Motor(-pw_turn, pw_turn)
            while adc27.read_u16() > md_adc(27)-100:
                Motor(-pw_turn, pw_turn)
            while adc27.read_u16() < md_adc(27):
                Motor(-pw_turn, pw_turn)
            time.sleep_ms(10)
            Motor(pw_turn, -pw_turn)
            time.sleep_ms(ofset)
            Motor(0, 0)
            time.sleep_ms(100)
    
    elif splr == 'r':
        if ncf == 'f':
            while chip.read(0) < md_adc(0):
                Motor(sl_motor, sl_motor)
            time.sleep_ms(30)
            Motor(-sl_motor, -sl_motor)
            time.sleep_ms(10)
            while chip.read(0) > md_adc(0):
                Motor(pw_turn, -15)
            time.sleep_ms(10)
            while chip.read(0) < md_adc(0):
                Motor(pw_turn, -15)
            time.sleep_ms(10)
            while adc26.read_u16() < md_adc(26)-200:
                Motor(pw_turn, -15)
            
            time.sleep_ms(10)
            Motor(-pw_turn, 15)
            time.sleep_ms(ofset)
            Motor(0, 0)
            time.sleep_ms(10)
        else:
            Motor(-sl_motor, -sl_motor)
            time.sleep_ms(40)
            while chip.read(0) > md_adc(0):
                Motor(pw_turn, -pw_turn)
            while adc26.read_u16() > md_adc(26)-100:
                Motor(pw_turn, -pw_turn)
            while adc26.read_u16() < md_adc(26):
                Motor(pw_turn, -pw_turn)
            time.sleep_ms(10)
            Motor(-pw_turn, pw_turn)
            time.sleep_ms(ofset)
            Motor(0, 0)
            time.sleep_ms(50)
    elif splr == 'p':
        Motor(ml, mr)            
    else:
        Motor(-30, -30)
        time.sleep_ms(ofset)
        Motor(0, 0)
        time.sleep(0.2)


def bline(ml, mr, kp, ncf, splr, pw_turn, ofset):
    while True:
        I = 0.0
        previous_I = 0.0
        previous_error = 0.0
        P = read_line_B()
        I = I + previous_I
        D = read_line_B() - previous_error             
        previous_I=I
        previous_error=read_line_B()                           
        PID_value = int ((kp*P) + (0.00012*I) + (0.1*D))
        Motor(-(ml + PID_value), -(mr - PID_value))            
        if chip.read(4) < md_adc(4) and chip.read(5) < md_adc(5):               
            break
    if ncf == 'c':
        if splr == 'p':
            while True:
                I = 0.0
                previous_I = 0.0
                previous_error = 0.0
                P = read_line_B()
                I = I + previous_I
                D = read_line_B() - previous_error             
                previous_I=I
                previous_error=read_line_B()                           
                PID_value = int ((kp*P) + (0.00012*I) + (0.2*D)) 
                Motor(-(ml + PID_value), -(mr - PID_value))
                if chip.read(2) < md_adc(2) or chip.read(3) < md_adc(3):               
                    break
            while True:
                I = 0
                previous_I = 0
                previous_error = 0
                P = read_line_B()
                I = I + previous_I
                D = read_line_B() - previous_error             
                previous_I=I
                previous_error=read_line_B()                           
                PID_value = int ((kp*P) + (0.000012*I) + (0.2*D)) 
                Motor(-(ml + PID_value), -(mr - PID_value))
                if chip.read(2) > md_adc(2) and chip.read(3) > md_adc(3):
                    time.sleep(0.1)
                    break  
        else:
            while True:
                Motor(-sl_motor , -sl_motor)                
                if chip.read(2) < md_adc(2)-100 or chip.read(3) < md_adc(3)-100:               
                    break
            Motor(30, 30)
            time.sleep_ms(30)
            Motor(0, 0)
            time.sleep(0.2)
            if splr == 'l':
                while chip.read(1) > md_adc(1):
                    Motor(-pw_turn, pw_turn)
                while chip.read(1) < md_adc(1):
                    Motor(-pw_turn, pw_turn)
                while adc27.read_u16() > md_adc(27)-100:
                    Motor(-pw_turn, pw_turn)
                Motor(pw_turn, -pw_turn)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
            
            elif splr == 'r':      
                while chip.read(0) > md_adc(0):
                    Motor(pw_turn, -pw_turn)
                while chip.read(0) < md_adc(0):
                    Motor(pw_turn, -pw_turn)
                while adc26.read_u16() > md_adc(26)-100:
                    Motor(pw_turn, -pw_turn)
                Motor(-pw_turn, pw_turn)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
            elif splr == 's':      
                Motor(ml, mr)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
                
    elif ncf == 'f':
        if splr == 'p':
            while True:
                Motor(-ml, -mr)
                if chip.read(2) < md_adc(2) or chip.read(3) < md_adc(3):               
                    break
            while True:
                Motor(-ml, -mr)
                if chip.read(2) > md_adc(2) or chip.read(3) > md_adc(3):               
                    break

        else:
            while True:
                Motor(-sl_motor, -sl_motor)                
                if chip.read(4) < md_adc(4) or chip.read(5) < md_adc(5):               
                    break
            Motor(30, 30)
            time.sleep_ms(30)
            Motor(0, 0)
            time.sleep(0.2)
            if splr == 'l':
                while chip.read(1) > md_adc(1):
                    Motor(-pw_turn, pw_turn)
                while chip.read(1) < md_adc(1):
                    Motor(-pw_turn, pw_turn)
                while adc27.read_u16() > md_adc(27)-100:
                    Motor(-pw_turn, pw_turn)
                Motor(pw_turn, -pw_turn)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
            
            elif splr == 'r':      
                while chip.read(0) > md_adc(0):
                    Motor(pw_turn, -pw_turn)
                while chip.read(0) < md_adc(0):
                    Motor(pw_turn, -pw_turn)
                while adc26.read_u16() > md_adc(26)-100:
                    Motor(pw_turn, -pw_turn)
                Motor(-pw_turn, pw_turn)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
            elif splr == 's':      
                Motor(ml, mr)
                time.sleep_ms(ofset)
                Motor(0, 0)
                time.sleep_ms(10)
   
    
def robo_fw_time(ml, mr, kp, delay, ofset):
    time.sleep(0.3)
    for i in range(delay):
        I = 0.0
        previous_I = 0.0
        previous_error = 0.0
        P = read_line_F()
        I = I + previous_I
        D = read_line_F() - previous_error             
        previous_I=I
        previous_error=read_line_F()                           
        PID_value = int ((kp*P) + (0.00012*I) + (0.2*D)) 
        Motor(ml + PID_value, mr - PID_value)
 
def u_turn(pw_turn, ofset):
    time.sleep(0.3)
    for i in range(30):
        I = 0.0
        previous_I = 0.0
        previous_error = 0.0
        P = read_line_B()
        I = I + previous_I
        D = read_line_B() - previous_error             
        previous_I=I
        previous_error=read_line_F()                           
        PID_value = int ((0.3*P) + (0.00012*I) + (0.2*D)) 
        Motor(-(30 + PID_value), -(30 - PID_value)) 
    Motor(30, 30)
    time.sleep_ms(50)
    Motor(0, 0)
    time.sleep(0.1)
    while chip.read(0) > md_adc(0):
        Motor(pw_turn, -pw_turn)
    while chip.read(0) < md_adc(0):
        Motor(pw_turn, -pw_turn)
    while adc26.read_u16() > md_adc(26)-100:
        Motor(pw_turn, -pw_turn)
    Motor(-pw_turn, pw_turn)
    time.sleep_ms(ofset)
    Motor(0, 0)
    time.sleep_ms(10)

    

    
    








