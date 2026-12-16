# from datetime import date 
# dt = date.today()
# # dt = date(2025,12,10)
# print(dt)
# print(dt.year)
# print(dt.month)
# print(dt.day)
# print(dt.weekday())

# from datetime import time
# t = time(20,10,12)
# print(t)

# from datetime import datetime 
# # dt = datetime.now() 
# dt = datetime(2023,10,12,14,14,14)
# print(dt)
# print(dt.year)
# print(dt.hour)


# from datetime import datetime,date,timedelta 
# today = datetime.today()
# print(today)
# yesterday = today - timedelta(days=1)
# print(yesterday)
# tomorrow = today + timedelta(days=1)
# print(tomorrow)
# t1 = datetime.now()
# t2 = datetime(2027,1,1)
# t = t2 - t1
# print(t.days)
# print(t.seconds)
# print(t.microseconds)

# from datetime import datetime
# dt = datetime.now()
# print(dt)
# print(dt.strftime("%d-%m-%Y"))
# print(dt.strftime("%d-%m-%y"))
# print(dt.strftime("%d %B,%Y"))
# print(dt.strftime("%d-%m-%Y %H %M %S"))
# print(dt.strftime("%d-%m-%Y %I%p"))

from time import sleep
for i in range(5):
    sleep(1)
    print("Hello")