import random
numtoguess = random.randint(1, 100)
while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))

        if guess < numtoguess:
            print("Too low!")
        elif guess > numtoguess:
            print("Too high!")
        else:
            print("Congratulations! You guesses the number.")
            break
    except ValueError:
        print("Please enter a valid number")
# generate a random number
#loop
# ask the user to make a guess
# if not a valid number
# print an Error
# if number<guess
# print too low
# if number >guess
# print too high
# else 
# print well done