riddle_answer = "echo"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guess = False

while guess != riddle_answer and not(out_of_guess):
	if guess_count < guess_limit:
		guess = input("I speak without a mouth and hear without ears.I have no body, but I come alive with the wind.What am I?: ")
		guess_count += 1
	else:
		out_of_guess = True
		
if guess == riddle_answer:
	print("You win")
else:
	print("you ran out of guesses🥲,the answer was echo")