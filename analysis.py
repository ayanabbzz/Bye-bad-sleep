DAYS = ["Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"]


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
        return earliestSleep, False

    bedtime = (wake_minutes - goal_minutes) % 1440
    hours = bedtime // 60
    minutes = bedtime % 60

    return f"{hours:02d}:{minutes:02d}", True

def check_sleepGoal(sleepdata, sleepGoal):
    met = []
    missed = []

    for day, hours in zip(DAYS, sleepdata):
        if hours >= sleepGoal:
            met.append(day)
        else:
            missed.append((day, sleepGoal - hours))

    return met, missed

def display_weeklySummary(name, sleepdata, sleepGoal, desiredWake, earliestSleep):
    print(f"\n--- Bye Bad Sleep Weekly Summary for {name} ---")

    total = calculate_total_sleep(sleepdata)
    average = calculate_average_sleep(sleepdata)
    bedtime, achievable = calculate_suggestedBedtime(sleepGoal, desiredWake, earliestSleep)
    met, missed = check_sleepGoal(sleepdata, sleepGoal)

    if achievable:
        print(f"Your schedule allows you to get {sleepGoal:g} hours of sleep per night.")
    else:
        print(f"Your schedule does not allow you to get {sleepGoal:g} hours of sleep per night.")

    print(f"Suggested Bedtime: {bedtime}")
    print(f"Daily Goal Reached: {', '.join(met) if met else 'None'}")

    if missed:
        missed_text = ", ".join(f"{day} ({short:g})" for day, short in missed)
    else:
        missed_text = "None"
    print(f"Daily Goal Missed: {missed_text}")

    print(f"Total Sleep Time: {total:g} hours")
    print(f"Average Sleep Time: {average:.2f} hours")
    print(f"Days of Goal Achieved: {len(met)} days")
