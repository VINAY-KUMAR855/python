import datetime as d
import pygame 
date =d.date(2024,5,28)
today = d.date.today()
time = d.time(12,30,0)
now=d.datetime.now()
a=pygame.get_init()
now=now.strftime("%H:%M:%S %m-%d-%y")
print(now)




