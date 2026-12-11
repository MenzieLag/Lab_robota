import random
import time


class Student:

    def __init__(self, name):
        self.name = name
        self.gladness = 50
        self.progress = 0
        self.alive = True
        self.money = 1500

    def to_work(self):
        print("Time to work")
        self.money += random.randint(300, 700)
        self.gladness -= 5
        self.progress -= 0.1

    def to_study(self):
        print("Time to study")
        self.progress += random.uniform(0.07, 0.3)
        if self.progress > 0.2:
            self.gladness += 1
        else:
            self.gladness -= 5

    def to_sleep(self):
        print("I will sleep")
        self.gladness += 1

    def to_chill(self):
        print("Rest time")
        self.gladness += 5
        self.progress -= 0.1
        self.money -= random.randint(200, 500)

    def is_alive(self):
        if self.progress < -0.5:
            print("Cast out...")
            self.alive = False
        elif self.gladness <= 0:
            print("Depression...")
            self.alive = False
        elif self.progress > 5:
            print("Passed externally...")
            self.alive = False
        elif self.money < 0:
            print("Ні копійки в кишені...")
            self.alive = False

    def end_of_day(self):
        print(f"Gladness = {round(self.gladness,2)}")
        print(f"Progress = {round(self.progress, 2)}")
        print(f"Money = {self.money}")

    def live(self, day):
        day_str = f" Day {day} of {self.name}'s life "
        print(f"{day_str:=^50}")

        
        if self.money < 1500:  
            self.to_work()
        elif self.progress < 0:
            self.to_study()
        elif self.gladness < 20:
            if self.money >= 250:
                self.to_chill()
            else:
                self.to_sleep()
        
        else:
            live_cube = random.randint(1, 5)
            if live_cube == 1:
                self.to_study()
            elif live_cube == 2:
                self.to_sleep()
            elif live_cube == 3:
                if self.money >= 200:
                    self.to_chill()
                else:
                    self.to_sleep()
            elif live_cube == 4:
                self.to_work()
            elif live_cube == 5:
                if self.money >= 1000:
                    self.to_chill()
                else:
                    self.to_study()

        self.end_of_day()
        self.is_alive()


nick = Student(name="Igor")
for day in range(365):
    if nick.alive==False:
        break
    time.sleep(0.02)
    nick.live(day)
