user_number = input("Enter your number: ")
result = 1

for el in user_number:
    result *= int(el)
user_number = result
while user_number > 9:
    result = 1
    for el in str(user_number):
        result *= int(el)
    user_number = result

print(user_number)