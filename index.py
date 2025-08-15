letterornumber = input("Enter a character: ")

if letterornumber.isalpha():
    print("It is a letter.")
elif letterornumber.isdigit():
    print("It is a number.")
else:
    print("It is neither a letter nor a number.")
