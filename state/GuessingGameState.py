from typing import List

from pydantic import BaseModel
import random

class GuessingGameState(BaseModel):
	player_name: str
	guesses: List[int] = []
	attempts: int = 0
	lower_bound: int = 1
	upper_bound: int = 20
	num_to_guess: int | None

def initialize_game_node(state: GuessingGameState) -> GuessingGameState:
	"""Initializes the game by setting the number to guess."""
	state.num_to_guess = random.randint(state.lower_bound, state.upper_bound)
	print("Number to guess: ", state.num_to_guess)
	state.attempts = 0
	state.guesses = []
	return state

def make_guess_node(state: GuessingGameState) -> GuessingGameState:
	"""The node that makes the guess"""
	guess = random.randint(state.lower_bound, state.upper_bound)
	print("Player's guess:", guess)
	state.guesses.append(guess)
	state.attempts += 1
	return state

def hint_node(state: GuessingGameState) -> GuessingGameState:
	"""Provides a hint to the player."""
	if state.guesses:
		last_guess = state.guesses[-1]
		if last_guess < state.num_to_guess:
			print(f"Hint: Your last guess of {last_guess} was too low.")
			state.lower_bound = last_guess + 1
		elif last_guess > state.num_to_guess:
			print(f"Hint: Your last guess of {last_guess} was too high.")
			state.upper_bound = last_guess - 1
	return state

def can_continue(state: GuessingGameState) -> str:
	"""Decides whether the game should continue."""
	if state.guesses and state.guesses[-1] == state.num_to_guess:
		print("Congratulations! You've guessed the number!")
		return "exit"
	elif state.attempts >= 6:
		print(f"Sorry, you've used all your attempts. The number was {state.num_to_guess}.")
		return "exit"
	else:
		return "continue"