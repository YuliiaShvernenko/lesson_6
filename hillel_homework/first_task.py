import string

user_letters = input("Enter two letters separated by '-': ")

index_1 = string.ascii_letters.index(user_letters[0])
index_2 = string.ascii_letters.index(user_letters[2])
result = string.ascii_letters[index_1:index_2+1]

print(result)