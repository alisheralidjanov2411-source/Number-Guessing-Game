import random
secret_number = random.randint(1, 100)
attempts = 0
print("I have selected a random number between 1 and 100. Can you guess it? You have 5 attempts.")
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
    
    if attempts == 5:
        print(f"Sorry, you didn't guess the number {secret_number}. Try again!")
        break