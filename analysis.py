DAYS = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"]


def calculate_averageSleep(sleepTime):
    if not sleepTime:
        return 0
    return sum(sleepTime) / len(sleepTime)

def calculate_totalSleep(sleepTime):
    return sum(sleepTime)

def calculate_suggestedBedtime(sleepGoal, desiredWake, earliestSleep):
    wake = desiredWake.split(":")
    earliest = earliestSleep.split(":")
    
    wakeMinutes = int(wake[0]) * 60 + int(wake[1])
    earliestMinutes = int(earliest[0]) * 60 + int(earliest[1])
    goalMinutes = round(sleepGoal * 60)
    availableMinutes = (wakeMinutes - earliestMinutes) % 1440

    if availableMinutes < goalMinutes:
        return earliestSleep, False

    bedtime = (wakeMinutes - goalMinutes) % 1440
    hours = bedtime // 60
    minutes = bedtime % 60

    return f"{hours:02d}:{minutes:02d}", True

def check_sleepGoal(sleepTime, sleepGoal):
    met = []
    missed_sleepGoal = []

    for i in range(len(sleepTime)):
        day = DAYS[i]
        hours = sleepTime[i]

        if hours >= sleepGoal:
            met.append(day)
        else:
            missed_sleepGoal.append((day, sleepGoal - hours))

    return met, missed_sleepGoal

def display_suggestedBedtime(sleepGoal, desiredWake, earliestSleep):
    bedtime, reach_sleepGoal = calculate_suggestedBedtime(sleepGoal, desiredWake, earliestSleep)

    print()
    if reach_sleepGoal:
        print(f"Your schedule allows you to get {sleepGoal:g} hours of sleep per night.")
    else:
        print(f"Your schedule does not allow you to get {sleepGoal:g} hours of sleep per night.")

    print(f"Suggested Bedtime: {bedtime}")
    print()

def display_weeklySummary(name, sleepTime, sleepGoal):
    print()
    print(f"{name}'s Weekly Summary".center(40))

    total = calculate_totalSleep(sleepTime)
    average = calculate_averageSleep(sleepTime)
    met, missed_sleepGoal = check_sleepGoal(sleepTime, sleepGoal)

    print(f"Daily Goal Reached on: {', '.join(met) if met else 'None'}")

    if missed_sleepGoal:
        missedText = ", ".join(f"{day} (by {short:g} hours)" for day, short in missed_sleepGoal)
    else:
        missedText = "None"
    print(f"Daily Goal Missed on: {missedText}")

    print(f"Total Sleep Time: {total:g} hours")
    print(f"Average Sleep Time: {average:.2f} hours")
    print(f"Days of Goal Achieved: {len(met)} days")
