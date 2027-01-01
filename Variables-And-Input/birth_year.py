# Question — Ask for a birth year and calculate approximate age.
# SOLUTION:

print("\n === AGE FINDER ===\n")
birth_year= int(input("Enter Your Birth Year(A.D): "))
current_year= int(input("Enter Current Year(A.D): "))
age= current_year - birth_year
print(f"\nYou Are {age} years old")