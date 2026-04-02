from gpiozero import LED
from time import sleep
tabIOUsed = [10,11,6,
             25,12,7]
while True:
    for ledd in tabIOUsed:
        lit = LED(ledd)
        lit.on()
        sleep(1) 