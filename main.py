from tracker import get_name, get_sleepGoal, get_desiredWake, get_earliestSleep, get_sleepTime
from analysis import display_suggestedBedtime, display_weeklySummary

print("Welcome to Bye Bad Sleep!\n")

name = get_name()
sleepGoal = get_sleepGoal()
desiredWake = get_desiredWake()
earliestSleep = get_earliestSleep()

display_suggestedBedtime(sleepGoal, desiredWake, earliestSleep)

sleepTime = get_sleepTime()

display_weeklySummary(name, sleepTime, sleepGoal)
