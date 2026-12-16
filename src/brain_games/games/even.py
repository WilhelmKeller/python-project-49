import random  # Ok for game logic; not used for cryptographic purposes

import prompt


def game_parity(name):
    print('Answer "yes" if the number is even, otherwise answer "no".')

    for i in range(0, 4):
        number = random.randint(1, 100)
        print(f"Question: {number}")

        if number % 2 == 0:
            right_answer = "yes"
        else:
            right_answer = "no"

        gamer_answer = prompt.string("Your answer: ").strip().lower()

        if gamer_answer == right_answer:
            i += 1
            if i == 3:
                print(f"Congratulations, {name}")
                return
            else:
                print("Correct!")
        else:
            print(
                f'"{gamer_answer}" is the wrong answer ;(. '
                f'The correct answer was "{right_answer}".'
                f"\nLet's try again, {name}!") 
            return

    
