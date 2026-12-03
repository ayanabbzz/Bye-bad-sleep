def get_name():
    while True:
        name = input("Enter your name: ").strip()

        if name:
            return name
        else:
        print("Please enter a name: ")
            
def get_sleepGoal():
    while True:
        try:
            sleepGoal = float(input(
                "Enter your sleep goal in hours (greater than 0 and up to 24).\n"
                "For example, enter 7.5 for 7 hours and 30 minutes: "
            ))

            if 0 < sleepGoal <= 24:
                return sleepGoal
            else:
                print("Invalid input. Please try again.")

        except ValueError:
            print("Please enter a valid number.")


def get_desiredWake():
    while True:
        desiredWake = input("Enter your desired wake-up time (HH:MM) in the format from 00:00 to 23:59: ")

        try:
            time = desiredWake.split(":")

            if len(time) != 2 or len(time[0]) != 2 or len(time[1]) != 2:
                print("Please enter the time in HH:MM format.")
                continue

            if not time[0].isdigit() or not time[1].isdigit():
                print("Please enter the time using digits only.")
                continue 

            hours = int(time[0])
            minutes = int(time[1])

            if 0 <= hours < 24 and 0 <= minutes < 60:
                return desiredWake
            else:
                print("Invalid time. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid time.")

def get_earliestSleep():
    while True:
        earliestSleep = input("Enter your earliest sleep time (HH:MM) in the format from 00:00 to 23:59: ")

        try:
            time = earliestSleep.split(":")

            if len(time) != 2 or len(time[0]) != 2 or len(time[1]) != 2:
                print("Please enter the time in HH:MM format.")
                continue

            if not time[0].isdigit() or not time[1].isdigit():
                print("Please enter the time using digits only.")
                continue 

            hours = int(time[0])
            minutes = int(time[1])

            if 0 <= hours < 24 and 0 <= minutes < 60:
                return earliestSleep
            else:
                print("Invalid time. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid time.")

def get_sleepTime():
    days = ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"]

    sleepdata = []

    for day in days:
        while True:
            try:
                hours = float(input(f"How many hours did you sleep on {day}? "))

                if 0 <= hours <= 24:
                    sleepdata.append(hours)
                    break
                else:
                    print("Invalid number of hours. Please try again.")

            except ValueError:
                print("Please enter a valid number.")

    return sleepdata
