from random import randint as random
higher = int(input("Enter the higher limit: "))
lower = int(input("Enter the lower limit: "))
number = random(lower, higher)
lives = 5
print(f"You have {lives} lives left.")
while lives >= 0:
    if lives == 0:
        print("You have no lives left. Game over!")
        break
    else:
        guess = int(input("Guess the number: "))
        if guess < number:
            print("Too low! Try again.")
            if guess - number < 5:
                print("You're very close! Try again.")
            elif guess - number < 10:
                print("You're close! Try again.")
        elif guess > number:
            print("Too high! Try again.")
            if guess - number < 5:
                print("You're very close! Try again.")
            elif guess - number < 10:
                print("You're close! Try again.")
        else:
            print("Congratulations! You've guessed the number.")
            break
    lives -= 1
    print(f"You have {lives} lives left.")
print(f"The number was: {number}")