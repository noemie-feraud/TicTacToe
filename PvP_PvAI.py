import random

# ------------------------------- PvP + PvAI VERSION -------------------------------

# Define all winning triplets as sets of cell numbers (1..9)
WINNING_COMBOS = [
    {1, 2, 3}, {4, 5, 6}, {7, 8, 9},      # rows
    {1, 4, 7}, {2, 5, 8}, {3, 6, 9},      # columns
    {1, 5, 9}, {3, 5, 7},                 # diagonals
]

# ------------------------------ Intro / display -----------------------------------

# Display a short introduction and indicate who plays X and who starts
def game_intro(player_1, player_2):
    print("\nBienvenue sur Tic Tac Toe ! \n"
          "Vous allez vous affronter à tour de rôle ! \n"
          "Un alignement (ligne, colonne, diagonale) gagne la partie. \n"
          f"{player_1} jouera avec les X, {player_2} avec les O. \n"
          f"{player_1} commence la partie !\n ")

# Create and return a fresh 3x3 board initialized with spaces
def new_board():
    # Initialize an empty list to hold 3 rows
    board = []
    # Build each row as a list of 3 spaces and append to the board
    for _ in range(3):
        row = [" ", " ", " "]
        board.append(row)
    return board

def print_board(board):
    for i in range(3):
        row = board[i]
        # Print a row in the form "X | O | X"
        print(f"{row[0]} | {row[1]} | {row[2]}")
        # Print a horizontal separator after rows 0 and 1
        if i < 2:
            print("-" * 9)

# --------------------------------- helpers -------------------------------------

# Check whether the board has no remaining empty cells
def full_board(board):
    # Scan all 9 cells; if any space remains, the board is not full
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                return False
    # If we never found a space, the board is full
    return True

# Convert (row, col) indices (0..2,0..2) to cell number (1..9)
def case_number(r, c):
    return r * 3 + c + 1

# Ask a yes/no question and accept French variants of yes
def ask_yes_no(prompt):
    # Read and normalize the user's input
    answer = input(prompt)
    answer = answer.strip().lower()
    # Accept 'o', 'oui' as confirmation
    if answer == "o" or answer == "oui":
        return True
    else:
        return False

# ---------------------- Game logic (win function + tour) ------------------------

# Determine if either 'X' or 'O' has completed a winning combo
def win(score):
    # Try both symbols, check each winning set against the played cells
    for sym in ("X", "O"):
        for combo in WINNING_COMBOS:
            # Count how many cells of the combo the player already occupies
            count_ok = 0
            for n in combo:
                if n in score[sym]:
                    count_ok = count_ok + 1
            # If all 3 are present, this symbol has won
            if count_ok == 3:
                return sym
    # No winner found
    return None

# Attempt to place a symbol at (r, c); reject the move if the cell is occuped
def replace_box(board, r, c, symbol):
    # Only place if the target cell is currently empty
    if board[r][c] == " ":
        board[r][c] = symbol
        return True
    # Inform the player that the cell is already taken
    print("\nLa case déjà prise. Choisis en une autre.\n")
    return False

# After a move, print the board and report whether the game has ended
def end_state(board, player_name, symbol, score):
    # Show the current board state
    print_board(board)
    # Check for a winner
    w = win(score)
    if w is not None:
        # Announce the winner and end the game
        print(f"\n{player_name} A GAGNÉ ! BIEN JOUÉ !!\n")
        return "WIN"
    # If no winner and the board is full, it's a draw
    if full_board(board):
        print("\nÉgalité.")
        return "DRAW"
    # Otherwise, continue the game
    return "CONTINUE"

def game_board(board, player_name, symbol, score):
    # Loop until a valid move is entered and placed
    while True:
        # Ask for row and column as strings
        row_text = input(f"\n{player_name} ({symbol}) rangée (1-3) : ")
        col_text = input(f"{player_name} ({symbol}) colonne (1-3) : ")

        # Reject non-digit inputs early
        if not row_text.isdigit() or not col_text.isdigit():
            print("\nSaisis des nombres entre 1 et 3.")
            continue

        # Convert to zero-based indices
        r = int(row_text) - 1
        c = int(col_text) - 1

        # Enforce the 3x3 bounds
        if r < 0 or r > 2 or c < 0 or c > 2:
            print("\nHors plateau (1..3).")
            continue

        # Try to place the symbol; if success, update score and stop asking
        placed = replace_box(board, r, c, symbol)
        if placed:
            score[symbol].add(case_number(r, c))
            break

    # Return whether we continue, win, or draw
    return end_state(board, player_name, symbol, score)

# Toggle a 0/1 player index; simple arithmetic swap
def player_switch(tour):
    # Compute 1 - current to switch 0<->1
    return 1 - tour

# ---------------------------- AI (required function) -------------------------------

# Choose an AI move: prefer center often; otherwise pick a random empty cell
def ordinateur(board, signe):
    # Flatten the 3x3 board into a single list of 9 cells
    cells = []
    for r in range(3):
        for c in range(3):
            cells.append(board[r][c])

    # Collect indices of all empty cells
    empties = []
    for i in range(9):
        if cells[i] == " ":
            empties.append(i)

    # If no empty cells remain, no move is possible
    if len(empties) == 0:
        return False

    # Random helpers for decision making
    from random import randint, choice
    # Prefer taking the center (index 4) with 2/3 probability if it's free
    if 4 in empties and randint(1, 3) != 1:
        return 4

    # Otherwise, choose randomly among the remaining empty cells
    return choice(empties)

# Execute the AI's turn, update the board/score, and report the new state
def game_board_ai_turn(board, ai_name, ai_symbol, score):
    # Ask the AI for a move index (0..8) or False if none
    idx = ordinateur(board, ai_symbol)
    # If no move is available, declare a draw
    if idx is False:
        print_board(board)
        print("\nÉgalité.")
        return "DRAW"

    # Translate flat index to (row, col)
    r = idx // 3
    c = idx % 3
    # Place the AI's symbol (the cell is known to be empty)
    board[r][c] = ai_symbol
    # Record the move in the AI's score set
    score[ai_symbol].add(case_number(r, c))

    # Inform the user that the AI played
    print(f"\nIA ({ai_symbol}) joue...\n")
    # Return whether we continue, win, or draw
    return end_state(board, "IA", ai_symbol, score)

# ------------------------------------ Orchestrator PVP -------------------------------------------

# Run a full Player vs Player session 
def orchestrator_pvp():
    # Ask for player names; provide defaults if blank
    p1 = input("\nPseudo du Joueur 1 : ").strip() or "Joueur 1"
    p2 = input("\nPseudo du Joueur 2 : ").strip() or "Joueur 2"

    # Outer loop to allow multiple games in a row
    while True:
        # Randomly choose which logical player starts
        # (We will map the starting player to 'X' below)
        players = ['player_1', 'player_2']
        player = random.choice(players)

        # Assign 'X' to the chosen starter; 'O' to the other
        if player == 'player_1':
            name_x, name_o = p1, p2
        else:
            name_x, name_o = p2, p1

        # Show intro and set up a fresh board and score sets
        game_intro(name_x, name_o)
        board = new_board()
        score = {'X': set(), 'O': set()}
        sym = 'X'
        print_board(board)

        # Main per-turn loop until win or draw
        while True:
            # Choose whose turn it is based on the current symbol
            name = name_x if sym == 'X' else name_o
            # Execute the player's move
            state = game_board(board, name, sym, score)
            # Stop if the game has ended
            if state in ("WIN", "DRAW"):
                break
            # Otherwise, switch the symbol for the next turn
            sym = 'O' if sym == 'X' else 'X'

        # Ask whether to replay another game
        if not ask_yes_no("\nRejouer ? (o/n) : "):
            print("\nMerci d'avoir joué !\n")
            break
        # Optionally change player names for the next game
        if not ask_yes_no("Garder les mêmes noms ? (o/n) : "):
            p1 = input("\nNouveau pseudo Joueur 1 : ").strip() or "Joueur 1"
            p2 = input("Nouveau pseudo Joueur 2 : ").strip() or "Joueur 2"

# ------------------------------------- Orchestrator PVAI --------------------------------------------

# Run a full Player vs AI session 
def orchestrator_ai():
    # Ask for the player's name and set the AI label
    player_1 = input("\nVotre pseudo : ").strip() or "Joueur"
    ai = "IA"
    # Randomly decide who starts (and thus gets 'X')
    player = random.choice(['player_1', 'IA'])
    name_x, name_o = (player_1, ai) if player == 'player_1' else (ai, player_1)

    # Outer loop for multiple games
    while True:
        # Show intro and set up the fresh game state
        game_intro(name_x, name_o)
        board, score, symbol = new_board(), {'X': set(), 'O': set()}, 'X'
        print_board(board)

        # Alternate turns until the game ends
        while True:
            # If it's X's turn, decide whether X is AI or player
            if symbol == 'X':
                state = game_board_ai_turn(board, ai, 'X', score) if name_x == ai else game_board(board, name_x, 'X', score)
            else:
                # Otherwise, it's O's turn; again decide AI vs player
                state = game_board_ai_turn(board, ai, 'O', score) if name_o == ai else game_board(board, name_o, 'O', score)
            # Break if win or draw
            if state in ("WIN", "DRAW"): break
            # Otherwise, switch symbol for next turn
            symbol = 'O' if symbol == 'X' else 'X'

        # Ask whether to replay
        if not ask_yes_no("Rejouer ? (o/n) : "):
            print("\nMerci d'avoir joué !\n"); break

        # Optionally change the player displayed name
        if not ask_yes_no("Garder le même nom ? (o/n) : "):
            player_1 = input("\nNouveau pseudo : ").strip() or "Joueur"
            # Update the side that belongs to the player
            if name_x != ai: name_x = player_1
            else: name_o = player_1

        # Optionally swap who starts next time (swap X and O names)
        if not ask_yes_no("Garder le même ordre de départ ? (o/n) : "):
            name_x, name_o = name_o, name_x

# -------------------------------------- Main Orchestrator -------------------------------------------

# Entry point menu to choose between PvP and PvAI modes
def orchestrator():
    # Read the chosen mode; default to PvP for any input other than "2"
    mode = input("\nMode de jeu ? 1 = Joueur vs Joueur | 2 = Joueur vs IA : ").strip()
    # Launch the corresponding orchestrator
    if mode == "2":
        orchestrator_ai()
    else:
        orchestrator_pvp()

# Run the orchestrator only when this file is executed directly
if __name__ == "__main__":
    orchestrator()
