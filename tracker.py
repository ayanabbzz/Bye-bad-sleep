def get_name():
    while True:
        name = input("Enter your name: ").strip()

        if name:
            return name
        else:
            print("Please enter a name.")


def get_sleepGoal():
    while True:
        sleepGoal = input(
            "Enter your sleep goal in whole hours (1 to 24): "
        )

        if not sleepGoal.isdigit():
            print("Please enter a valid whole number.")
        elif 1 <= int(sleepGoal) <= 24:
            return int(sleepGoal)
        else:
            print("Invalid input. Please try again.")


def get_desiredWake():
    while True:
        desiredWake = input("Enter your desired wake-up time (HH:MM) in the format from 00:00 to 23:59: ")
        time = desiredWake.split(":")

        if len(time) != 2 or len(time[0]) != 2 or len(time[1]) != 2:
            print("Please enter the time in HH:MM format.")
        elif not time[0].isdigit() or not time[1].isdigit():
            print("Please enter the time using digits only.")
        elif int(time[0]) < 24 and int(time[1]) < 60:
            return desiredWake
        else:
            print("Invalid time. Please try again.")


def get_earliestSleep():
    while True:
        earliestSleep = input("Enter your earliest sleep time (HH:MM) in the format from 00:00 to 23:59: ")
        time = earliestSleep.split(":")

        if len(time) != 2 or len(time[0]) != 2 or len(time[1]) != 2:
            print("Please enter the time in HH:MM format.")
        elif not time[0].isdigit() or not time[1].isdigit():
            print("Please enter the time using digits only.")
        elif int(time[0]) < 24 and int(time[1]) < 60:
            return earliestSleep
        else:
            print("Invalid time. Please try again.")


def get_sleepTime():
    days = ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"]

    sleepTime = []

    for day in days:
        while True:
            hours = input(f"How many hours did you sleep on {day}? ")

            if not hours.isdigit():
                print("Please enter a valid whole number.")
            elif 0 <= int(hours) <= 24:
                sleepTime.append(int(hours))
                break
            else:
                print("Invalid number of hours. Please try again.")

    return sleepTime
