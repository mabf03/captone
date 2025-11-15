import random

attempts_list = []

def show_score():
    if len(attempts_list) <= 0:
        print("There is currently no high score it's yours for the taking!")
    else:
        print("The current high score is {} attempts".format(min(attempts_list)))


def start_game():
    random_number = random.randint(1, 10)
    print("Hey there, welcome to the game of guesses!")
    player_name = input("Enter your name: ")

    wanna_play = input("Hi {}, would you like to play the guessing game? (yes/no) ".format(player_name))

    attempts = 0
    show_score()

    while wanna_play.lower() == "yes":
        try:
            guess = input("Pick a number between 1 and 10: ")

            if int(guess) < 1 or int(guess) > 10:
                raise ValueError("Please guess a number within the given range.")

            attempts += 1

            if int(guess) == random_number:
                print("Congrats! You guessed it right!")
                print("It took you {} attempts.".format(attempts))

                attempts_list.append(attempts)
                play_again = input("Would you like to play again? (yes/no) ")

                if play_again.lower() == "no":
                    print("That's cool, have a nice day!")
                    break

                # reset for new round
                attempts = 0
                random_number = random.randint(1, 10)
                show_score()

            elif int(guess) < random_number:
                print("It's higher!")

            elif int(guess) > random_number:
                print("It's lower!")

        except ValueError as err:
            print("Oh! That is not a valid value. Try again...")
            print("({})".format(err))

    print("Thanks for playing!")


if __name__ == "__main__":
    start_game()
