from machine import Pin
import time

_sw = Pin( 9, Pin.IN)
_bz = Pin( 21, Pin.OUT)

def bz():
    _bz.value(1)
    time.sleep(0.3)
    _bz.value(0)
    time.sleep(0.3)
    

def sw():
    while _sw.value() == 1:
        print(_sw.value())
        time.sleep(0.1)



