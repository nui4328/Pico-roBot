from machine import I2C, Pin
import EEPROM_CAT24C32 

sda=machine.Pin(16)
scl=machine.Pin(17)
i2c=machine.I2C(0,sda=sda, scl=scl, freq=400000)
i2caddr=80 
eeprom = EEPROM_CAT24C32.CAT24C32(i2c,i2caddr)

eeprom.write(0, '234')
#print(eeprom.read(0, 3).decode('utf-8'))



def add_eep():
    eeprom.write(2, '123')
    eeprom.write(10, '123')
    eeprom.write(20, '123')
    eeprom.write(30, '123')
    eeprom.write(40, '123')
    eeprom.write(50, '123')
    eeprom.write(5, '123')
    eeprom.write(15, '123')
    eeprom.write(25, '123')
    eeprom.write(35, '123')
    eeprom.write(45, '123')
    eeprom.write(55, '123')
    eeprom.write(60, '12345')
    eeprom.write(65, '12345')
    eeprom.write(70, '12345')
    eeprom.write(75, '12345')
'''
def add_eep():
    eeprom.write(0, '123')
    eeprom.write(1, '123')
    eeprom.write(2, '123')
    eeprom.write(3, '123')
    eeprom.write(4, '123')
    eeprom.write(5, '123')
    eeprom.write(6, '123')
    eeprom.write(7, '123')
    eeprom.write(8, '123')
    eeprom.write(9, '123')
    eeprom.write(10, '123')
    eeprom.write(11, '123')
    eeprom.write(12, '12345')
    eeprom.write(13, '12345')
    eeprom.write(14, '12345')
    eeprom.write(15, '12345')
'''
add_eep()
snesor_a = int(eeprom.read(60, 5).decode('utf-8'))

#print(type(snesor_a))
print(snesor_a)