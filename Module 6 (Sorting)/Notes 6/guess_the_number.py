import random

num_to_guess = random.randint(14, 100)
guess = int(input())

while guess != num_to_guess:
    if guess > num_to_guess:
        print('Too High')
    elif guess < num_to_guess:
        print('Too Low')
    guess = int(input())

print("You guessed correct")