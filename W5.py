import random

while True:
    number = random.randint(1, 10)
    guesses_left = 5

    while guesses_left > 0:
        try:
            guess = int(input("Guess a number between 1 and 10: "))
        except ValueError:
            print("This isn't an integer")
            continue

        if guess == number:
            print("Correct!")
            break
        else:
            guesses_left -= 1
            print("Wrong!")

            if guesses_left > 0:
                print(f"You have {guesses_left} guesses left.")
            else:
                print(f"You've used all 5 guesses. The number was {number}.")

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again == "yes":
        print("Starting again")
    elif play_again == "no":
        print("Goodbye")
        break
    else:
        print("Please type yes or no")
        break
