import prompt

from brain_games.games.even import game_parity


def main() -> None:
    print("Welcome to the Brain Games!")
    name = prompt.string("May I have your name? ")
    print(f"Hello, {name}!")
    game_parity(name)


if __name__ == "__main__":
    main()