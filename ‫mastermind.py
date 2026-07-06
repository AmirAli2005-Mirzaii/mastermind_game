from utils import generate_secret, count_bulls, count_cows, save_game_log

MAX_ATTEMPTS = 20

def get_valid_guess():
    while True:
        guess_str = input("Enter your 4-digit guess: ").strip()
        if len(guess_str) != 4:
            print("Input must be exactly 4 digits.")
            continue
        if not guess_str.isdigit():
            print("Input must contain only digits.")
            continue
        guess = [int(ch) for ch in guess_str]
        if len(set(guess)) != 4:
            print("Digits must not repeat.")
            continue
        return guess

def play_game():
    print("=" * 42)
    print("        Welcome to MasterMind!")
    print(" Guess the 4-digit secret number.")
    print(" All digits are unique (0-9).")
    print(f" You have {MAX_ATTEMPTS} attempts. Good luck!")
    print("=" * 42)

    secret = generate_secret()
    play_records = []

    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"\n--- Attempt {attempt} of {MAX_ATTEMPTS} ---")
        guess = get_valid_guess()
        bulls = count_bulls(secret, guess)
        cows = count_cows(secret, guess)
        print(f"Bulls: {bulls}  Cows: {cows}")

        play_records.append({
            'attempt': attempt,
            'guess': guess,
            'bulls': bulls,
            'cows': cows
        })

        if bulls == 4:
            print("\nCongratulations! You guessed the secret number!")
            print(f"You won in {attempt} attempts.")
            save_game_log(secret, play_records, True, attempt)
            return

    print("\nGame over! You have used all attempts.")
    print(f"The secret number was: {' '.join(map(str, secret))}")
    save_game_log(secret, play_records, False, MAX_ATTEMPTS)

if __name__ == '__main__':
    play_game()