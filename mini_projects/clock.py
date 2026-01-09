from tkinter import *     # we are not using alias (as) mean we in every methods calling is directly. not using tk.Tk()

from datetime import datetime, timezone, timedelta, time

# Define the IST offset (UTC+5:30)
ist_offset = timezone(timedelta(hours=5, minutes=20.01), name='IST')

# Get the current time with the IST timezone directly
# datetime_india = datetime.now(tz=ist_offset)

# print(f"Current Date Time in IST (fixed offset): {datetime_india}")
# # Example output: Current Date Time in IST (fixed offset): 2025-01-10 11:30:00.123456+05:30

sort_form = ["Mon", "Tue", "Wed", "Thur", "Fri", "Sat", "Sun"]



def date_time():
    time= datetime.now(tz=ist_offset)
    hr = time.strftime('%H')
    min = time.strftime('%M')
    sec = time.strftime('%S')
    ampm = time.strftime('%p')
    baar = time.strftime('%A')

    lab_hr.config(text = hr)
    lab_min.config(text = min)
    lab_sec.config(text = sec)
    lab_ampm.config(text = ampm)
    lab_baar.config(text = baar[0:3])

    lab_hr.after(200, date_time)
#
# def date_time():
#     time = datetime.datetime.now()  # current time getting
#     hr = time.strftime('%I')  # for hour in string formate
#     min = time.strftime('%M') # for min in  " "     " "
#     sec = time.strftime('%S') # for sec " "      '  "
#     am = time.strftime('%p')
#
#
#     lab_hr.config(text=hr)
#     lab_min.config(text=min)
#     lab_sec.config(text=sec)
#     lab_ampm.config(text=am)
#
#     lab_hr.after(200, date_time)  #.after mane recalling 1000 ms ar poor aabar call hobe tai gui ai changes hobe
#
#
mainScreen = Tk()    # This is main / core screen and Tk() is class and mainscreen is a object now we can use methods on mainscreen.
# Wirting in the middel for widgets and elements ->

mainScreen.title("     Digital Clock  ")  # title of the window screen like app name

mainScreen.geometry("300x180") # this mean the min window size on opening. 500x250 px

mainScreen.config(bg='black') # adding backgrount color using bg and whick element using config

lab_hr = Label(mainScreen, text="01", bg='black',font=('Roboto Mono', 30), fg="#04efef" )
#                mainClass name        font name           size   font color
lab_hr.place(x=30, y=30,height=100, width=50)
#placeoflabhr x = padding or spacing between horizontliy and y = vertical height of box(lable) and weight

lab_dot = Label(mainScreen, text=":", font=('Roboto Mono', 30),bg='black', fg="#04efef" )
lab_dot.place(x=80, y=45,height=60, width=15)

lab_min = Label(mainScreen, text="01",bg='black', font=('Roboto Mono', 30), fg="#04efef" )
lab_min.place(x=100, y=30,height=100, width=50)

lab_dot2 = Label(mainScreen, text=":", bg='black',font=('Roboto Mono', 30), fg="#04efef" )
lab_dot2.place(x=150, y=45,height=60, width=15)

lab_sec = Label(mainScreen, text="01",bg='black', font=('Roboto Mono', 30), fg="#04efef" )
lab_sec.place(x=170, y=30,height=100, width=50)


lab_ampm = Label(mainScreen, text="am",bg='black', font=('Roboto Mono', 15), fg="red" )
lab_ampm.place(x=220, y=28,height=60, width=55)

lab_baar = Label(mainScreen, text="Tue",bg='black', font=('Roboto Mono', 18), fg="red" )
lab_baar.place(x=70, y=100,height=60, width=65)

date_time()

mainScreen.mainloop() # This is a loop for countinues running the screen.