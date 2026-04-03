import random
secret_number = random.randint(1, 20)
attempts = 0
print("I am thinking of a number between 1 and 20. Can you guess it?")
while True: 
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess < secret_number:
        print("Too low. Try again.")
    elif guess > secret_number:
        print("Too high. Try again.")
    else:
        print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
        break