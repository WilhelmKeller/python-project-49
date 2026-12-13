from brain_games.cli import user_name


def main() -> None:
    print("Welcome to the Brain Games!")
    name = user_name()
    print(f"Hello, {name}!")


if __name__ == "__main__":
    main()