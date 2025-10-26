import datetime

class Event:
    def __init__(self, name, starttime, endtime, attending,date):
        self.name = name
        self.starttime = datetime.time(int(starttime.split(":")[0]), int(starttime.split(":")[1]))
        self.endtime = datetime.time(int(endtime.split(":")[0]), int(endtime.split(":")[1]))
        self.attending = attending == True
        self.date = datetime.date(int(date.split("-")[0]), int(date.split("-")[1]), int(date.split("-")[2]))


def update_data(lines,index):
    f = open("classbookingdata.txt", "w")
    data = lines[index].split()
    classes[index].attending = not classes[index].attending
    lines[index] = f"{data[0]} {data[1]} {data[2]} {data[3]} {data[4]}\n"
    f.writelines(lines)


def add_event(name, starttime, endtime, attending, date):
    f = open("classbookingdata.txt", "a")
    classes.append(Event(name, starttime, endtime, attending, date))
    f.write(f"\n{classes[-1].name} {classes[-1].starttime} {classes[-1].endtime} {classes[-1].attending} {classes[-1].date}")
    f.close()


f = open("classbookingdata.txt")

#creates array of all lines in "classbookingdata.txt"
lines = list(f.readlines())
classes = []

for n in range(len(lines)):

    #data is an array of each word within the current line
    data = lines[n].split()

    if len(data) <= 4: #skips lines that do not contain 5 values to avoid errors
        continue
    else:
        classes.append(Event(data[0], data[1], data[2], data[3] , data[4]))
f.close()



while True:
    #Displays classes details
    for x in range(len(classes)):
        print(f"\nClass: {classes[x].name}\nstarts:{classes[x].starttime}\nEnds:{classes[x].endtime}\nattending:{classes[x].attending}\ndate:{classes[x].date}")

    #Takes input from the command line
    user_input = input("please input the names of a class you would like to sign up to/cancel booking up to or use command /add to create a new event")


    if user_input == "/add":
        #code for adding events
        add_event(input("please enter event name"),input("please input the start time with the hours and minutes seperated with a :"),input("please input the start time with the hours and minutes seperated with a :"), False, input("please input the date with the day month and year seperated by a - in the form yyyy-mm-dd"))

    for x in range(len(classes)):

        for y in range(len(user_input.split())):

            if classes[x].name == user_input.split()[y]:
                update_data(lines,x)



"""Boxing 12 13 False 
Tennis 14 15 False 
MMA 18 19 True 
Cardio 9 11 False"""
