import random
import datetime

def generate_secret():
    digits = []
    while len(digits) < 4:
        d = random.randint(0, 9)
        if d not in digits:
            digits.append(d)
    return digits

def count_bulls(secret, guess):
    bulls = 0
    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
    return bulls

def count_cows(secret, guess):
    cows = 0
    for i in range(4):
        if guess[i] != secret[i] and guess[i] in secret:
            cows += 1
    return cows

def save_game_log(secret, play_records, won, attempts):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    secret_str = ' '.join(map(str, secret))
    with open('game_log.txt', 'a', encoding='utf-8') as f:
        f.write("===== GAME =====\n")
        f.write(f"Timestamp: {timestamp}\n")
        f.write(f"SECRET: {secret_str}\n")
        f.write("-----\n")
        for rec in play_records:
            guess_str = ' '.join(map(str, rec['guess']))
            f.write(f"#{rec['attempt']:02d} {guess_str}  Bulls: {rec['bulls']}  Cows: {rec['cows']}\n")
        if won:
            f.write(f"RESULT WIN in {attempts} attempts\n")
        else:
            f.write(f"RESULT LOSS (secret was {secret_str})\n")
        f.write("===== END =====\n\n")