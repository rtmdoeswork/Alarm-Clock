import datetime as dt
import time
import pygame

def Alarm():
    while True:
        set_hours = input("Enter the hours: ")
        if set_hours.isdigit() == True:
            pass
            if len(set_hours) == 2:
                pass
                if int(set_hours) <= 23:
                    break
                else:
                    print("Can't be over 24h")
                    continue
            else:
                print("Must be 2 characters.")
                continue
        else:
            print("Must be digits.")
            continue

    while True:
        set_minutes = input("Enter the minutes: ")
        if set_minutes.isdigit() == True:
            pass
            if len(set_minutes) == 2:
                pass
                if int(set_minutes) <= 59:
                    break
                else:
                    print("Can't be over 59 minutes")
                    continue
            else:
                print("Must be 2 characters.")
                continue
        else:
            print("Must be digits.")
            continue

    while True:
        set_seconds = input("Enter the seconds: ")
        if set_seconds.isdigit() == True:
            pass
            if len(set_seconds) == 2:
                pass
                if int(set_seconds) <= 59:
                    break
                else:
                    print("Can't be over 59 seconds")
                    continue
            else:
                print("Must be 2 characters.")
                continue
        else:
            print("Must be digits.")
            continue

    alarm = f"{set_hours}:{set_minutes}:{set_seconds}"
    return alarm

def main():
    running = True
    set_alarm = Alarm()
    while running:
        current_time = dt.datetime.now().strftime("%H:%M:%S")

        if set_alarm == current_time:
            print("Alarm is ringing!")
            
            pygame.mixer.init()  
            pygame.mixer.music.load("alarm.mp3")
            pygame.mixer.music.play()
            while pygame.mixer_music.get_busy():
                time.sleep(1)
            break
        elif set_alarm != current_time:
            print(current_time)
            time.sleep(1)

if __name__ == '__main__':
    main()