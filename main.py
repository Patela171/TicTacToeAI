import numpy as np
import time
import random
import pickle

players = ["X", "O"]

Q = {}
alpha = 0.5  # Learning Rate
epsilon = 0.5  # Exploration Rate (10%)
discount_factor = 1.0  # Discounting future possibilities


# State: The state of the board, a numpy array
# Action: Coordinates of our action, a tuple
def get_Q_value(state, action):
  state_str = np.array2string(state)  # Converting state to a string
  # If state hasnt been explored before, initialize the value to 0.0
  if (state_str, action) not in Q:
    Q[(state_str, action)] = 0.0
  return Q[(state_str, action)]


def available_moves(state):
  possible_moves = []
  for r in range(3):
    for c in range(3):
      if state[r][c] == "-":
        possible_moves.append((r, c))  # Append r,c as a tuple
  return possible_moves


# Returns the action the bot will take, given current board state
def choose_action(state, train=False):
  actions = available_moves(state)
  if random.uniform(0, 1) < epsilon and train:
    # Do something random
    return random.choice(actions)
  else:
    # Do something good
    Q_values = [get_Q_value(state, action) for action in actions]
    max_Q = max(Q_values)  # Find highest Q_value
    best_actions = [
      actions[i] for i in range(len(Q_values)) if Q_values[i] == max_Q
      ]

    return random.choice(best_actions)


def checkBoard(board, player):
  # Make it so this function checks if player has won, instead of just "X"
  Xs = board == player
  return (np.sum(Xs,axis=0)==3).any() or\
  (np.sum(Xs,axis=1)==3).any() or\
  (np.diagonal(np.fliplr(board))==player).all() or\
    (np.diagonal(board)==player).all()


def evaluateBoard(board):
  # Return +1 if X won, return -1 if O won, and return 0 in all other cases
  if checkBoard(board, "X"):
    return 1
  if checkBoard(board, "O"):
    return -1
  return 0


# Update the Q value for a state action pair
def update_Q_value(state, action, reward, next_state):
  # Q learning formula == alpha(reward + discount_factor * Max_Q_NextMove - Q)
  next_Q_values = [
    get_Q_value(next_state, next_action) for next_action in available_moves(next_state)
  ]

  # Find the maximum Q value for the next possible moves
  max_next_Q = 0.0
  if len(next_Q_values) > 0:
    max_next_Q = max(next_Q_values)

  state_str = np.array2string(state)  # Converting state to a string
  if (state_str, action) not in Q:
    Q[(state_str, action)] = 0.0

  # Update Q learning with fancy formula
  Q[(state_str, action)] += alpha * (reward + discount_factor + max_next_Q -  Q[state_str, action])


#HOMEWORK
# Create a game_over(state) function, that will take in the state of the board, and return True if the game is over, and return False if the game is not over
def game_over(state):
  if evaluateBoard(state) == 0 and "-" in state:
    return False
  return True

training = False
if training:
  wins = 0
  loss = 0
  tie = 0
  # Loop for certain amount of games
  for i in range(40000):
    if i % 1000 == 0:
      print(f"Training Round: {i} -> {wins}:{loss}:{tie}")
      wins = loss = tie = 0
      epsilon = epsilon/1.5 # Lowering the learning rate to hone in on a strategy
    # Resetting the game board
    state = np.array([["-", "-", "-"],["-", "-", "-"],["-", "-", "-"]])
    history = []
    while not game_over(state):
      # AI Player takes turn
      action = choose_action(state, train=True) # Gives a tuple (x,y) of where to move
      next_state = state.copy()
      next_state[action[0], action[1]] = "X"
      history.append([state, action, next_state])
      # reward = evaluateBoard(next_state)
      # update_Q_value(state, action, reward, next_state)
      
      # Training player (random bot) takes a turn
      if not game_over(next_state):
        # Simulate random move
        moves = available_moves(next_state)
        action = random.choice(moves)
        next_next_state = next_state.copy()
        next_next_state[action[0], action[1]] = "O"
        # reward = evaluateBoard(next_next_state)
        # update_Q_value(state, action, reward, next_state)
        state = next_next_state
      else:
        state = next_state
        
    # Keep track of match history
    reward = evaluateBoard(state)
    for move in reversed(history):
      update_Q_value(move[0], move[1], reward, move[2])
    if reward == 1: wins += 1
    if reward == 0: tie += 1
    if reward == -1: loss += 1
  
  with open("weights.pkl", "wb") as file:
    pickle.dump(Q, file)
else:
  with open("weights.pkl", "rb") as file:
    Q = pickle.load(file)

# Testing our new bot!!!
state = np.array([["-", "-", "-"],
                  ["-", "-", "-"],
                  ["-", "-", "-"]])
while not game_over(state):
  # Action for AI player X
  action = choose_action(state)
  state[action[0], action[1]] = "X"
  print(state)
  # Random action for random player O
  if not game_over(state):
    moves = available_moves(state)
    action = random.choice(moves)
    state[action[0], action[1]] = "O"
    print(state)
    print()

  
# HOMEWORK
# Play around with our training code, find out how many training rounds you need
# To make your bot work decently
# Training Round 1000: 19/2/4
# Training Round 1500: 19/1/5
# Training Round 2000: 17/3/5 
# Training Round 2500: 11/3/11
# Training Round 3000: 16/3/6
# Training Round 3500: 15/3/7
# Training Round 4000: 16/3/6
# Training Round 4500: 12/3/10 
# Training Round 5000: 17/1/7

def play(tics, player):
  possible_moves = []
  if len(tics) == 3 and len(tics[0]) == 3:
    for r in range(3):
      for c in range(3):
        if tics[r][c] == "-":
          possible_moves.append([r, c])

    if len(possible_moves) == 0:
      return "no moves"
    move = random.choice(possible_moves)
    tics[move[0]][move[1]] = player
    return tics

  return "invalid input"


# Start server when `python main.py` is run
# if __name__ == "__main__":
#   from server import run_server

#   run_server({"play": play})
