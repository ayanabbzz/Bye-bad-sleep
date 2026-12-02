def calculate_average_sleep(sleepdata):
    if not sleepdata:
        return 0
    return sum(sleepdata) / len(sleepdata)

def calculate_total_sleep(sleepdata):
    return sum(sleepdata)

def calculate_suggestedBedtime(sleepGoal, desiredWake, earliestSleep):
    wake = desiredWake.split(":")
    earliest = earliestSleep.split(":")
    
    wake_minutes = int(wake[0]) * 60 + int(wake[1])
    earliest_minutes = int(earliest[0]) * 60 + int(earliest[1])
    goal_minutes = round(sleepGoal * 60)
    available_minutes = (wake_minutes - earliest_minutes) % 1440

    if available_minutes < goal_minutes:
        print("Your sleep goal cannot be achieved.")
        return earliestSleep

    bedtime = (wake_minutes - goal_minutes) % 1440
    hours = bedtime // 60
    minutes = bedtime % 60

    return f"{hours:02d}:{minutes:02d}"

def check_sleepGoal(sleepdata, sleepGoal):
    average_sleep = calculate_average_sleep(sleepdata)

    if average_sleep < sleepGoal:
        difference = sleepGoal - average_sleep

        print(f"Your average sleep is {average_sleep:.2f} hours.")
        print(f"You missed your daily sleep goal by an average of {difference:.2f} hours.")
    else:
        print(f"Your average sleep is {average_sleep:.2f} hours, which meets or exceeds your goal of {sleepGoal} hours.")