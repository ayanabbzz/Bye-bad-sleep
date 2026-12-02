def calculate_average_sleep(sleep_data):
    if not sleep_data:
        return 0
    return sum(sleep_data) / len(sleep_data)

def calculate_total_sleep(sleep_data):
    return sum(sleep_data)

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