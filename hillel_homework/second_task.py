import string

user_number = int(input("Enter your number: "))

if user_number < 0:
    print("Your number shouldn't be < 0 ")
elif user_number >= 8640000:
    print("Your number should be < 8640000")
else:
    d, number_1 = divmod(user_number, 24*60*60)
    h, number_2 = divmod(number_1, 60*60)
    m, s = divmod(number_2, 60)
    print(f"{d} days, {str(h).zfill(2)}:{str(m).zfill(2)}:{str(s).zfill(2)}")
