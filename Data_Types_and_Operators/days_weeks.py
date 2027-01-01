# Question — Convert days into weeks and remaining days.
# SOLUTION:

days=int(input('Enter the number of days: '))
weeks=days//7
rem_days= days%7
print(f"{days}days ={weeks}weeks and {rem_days}days")