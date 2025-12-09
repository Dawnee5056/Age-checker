year_of_birth = int(input("Enter your year of birth: "))
current_year = 2025
age = current_year - year_of_birth
print("You are", age, "years old")
if age < 13:
    print("You are a child")
elif age<20:
    print("You are a teenager")
elif age<50:
    print("You are an adult")
else:
    print("You are a senior")