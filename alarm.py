import pygame
import time
import datetime
def set_alarm(alarm_time):
    print(f"alarm set for {alarm_time}")
    sound_file = "/home/majji-vinaykumar/Documents/python3/PROJECTS/Marco_Tony.mp3"
    is_running = True
    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        if current_time==alarm_time:
            print("Wake Up!")
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            is_running = False
        time.sleep(1)
if __name__=="__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
    
    
    
    
