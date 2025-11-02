# ------------------------------ Version PVP -----------------------------------

# definite winning combos in a function with tuple
WINNING_COMBOS = [
    {1, 2, 3}, {4, 5, 6}, {7, 8, 9},      # lines
    {1, 4, 7}, {2, 5, 8}, {3, 6, 9},      # columns
    {1, 5, 9}, {3, 5, 7},                 # diagonals
]

# ---------------------- Introduction's function / display ----------------------

def game_intro(player_1, player_2):
    print("\nBienvenue sur Tic Tac Toe ! \n"
          "Vous allez vous affronter à tour de rôle ! \n"
          "Un alignement (ligne, colonne, diagonale) gagne la partie. \n"
          f"{player_1} jouera avec les X, {player_2} avec les O. \n"
          f"{player_1} commence la partie ! \n")

# create board
def new_board():
    board = []
    for _ in range(3):
        row = [" ", " ", " "]
        board.append(row)
    return board

# display board
def print_board(board):
    for i, row in enumerate(board):
        print(f"{row[0]} | {row[1]} | {row[2]}")
        if i < 2:
            print("-" * 9) 

# -------------------------- replace those functions ---------------------------

def full_board(board):
    # if full board, end of the game -> display draw
    return all(cell != " " for row in board for cell in row)

def case_number(row, col):
    # (0,0) become 1; ...; (2,2) become 9
    return row * 3 + col + 1

    # asking if players want to restart 
def ask_yes_no(prompt):
    answer = input(prompt).strip().lower()
    return answer in ("o", "oui", "y", "yes")

# ------------------------ Game logic (win function + tour) ---------------------

# this fuction return if one of both players won
def win(score):
    """score = {'X': {1,5,9}, 'O': {2,3}}  -> renvoie 'X' / 'O' ou None"""
    for player_sym in ('X', 'O'):
        positions = score[player_sym]
        if any(combo.issubset(positions) for combo in WINNING_COMBOS):
            return player_sym
    return None

# Place "X" or "O" only if the cell is empty
def replace_box(board, row, col, symbol):
    if board[row][col] != " ":
        print("\nLa case déjà prise. Choisis en une autre. \n")
        return False
    board[row][col] = symbol
    return True

# one complete turn for the current player (HUMAN)
def game_board(board, player_name, symbol, score):
    while True:
        try:
            row = int(input(f"\n{player_name} ({symbol}) choisis, position rangée (1-3) : ")) - 1
            col = int(input(f"{player_name} ({symbol}) choisis, position colonne (1-3) : \n")) - 1
        except ValueError:
            print("Saisis des nombres entre 1 et 3.")
            continue

        if row not in range(3) or col not in range(3):
            print("Hors plateau (1..3).")
            continue

        # Store the played cell for win detection
        if replace_box(board, row, col, symbol):
            score[symbol].add(case_number(row, col))
            break

    print_board(board)

    # Stop the game if X or O plays a winning combo -> display "{player} has won"
    winner = win(score)
    if winner is not None:
        print(f"\n{player_name} A GAGNÉ ! BIEN JOUÉ !!")
        return "WIN"

    # Stop the game if the board is full -> display "Draw"
    if full_board(board):
        print("\nÉgalité.")
        return "DRAW"

    return "CONTINUE"

#loop up to 9; even -> 'X', odd -> 'O' (alternates 0↔1)
def player_switch(tour):
    return (tour + 1) % 2

# ---------------------- main function : The Orchestrator PvP ----------------------

def orchestrator():
    # Assign player names J1 and J2 / J1 = "X" and J2 = "O"
    player_1 = input("\nPseudo du Joueur 1 : ").strip()
    player_2 = input("Pseudo du Joueur 2 : ").strip()
    symbol_player_1 = "X"
    symbol_player_2 = "O"

    while True:
        game_intro(player_1, player_2)
        board = new_board()
        print_board(board)

        score = {'X': set(), 'O': set()}
        players = [(player_1, symbol_player_1), (player_2, symbol_player_2)]
        tour_index = 0  # 0 -> J1/X, 1 -> J2/O

        # Game flow
        while True:
            nom, sym = players[tour_index]
            state = game_board(board, nom, sym, score)
            if state in ("WIN", "DRAW"):
                break
            tour_index = player_switch(tour_index)

        # Play again or stop the game
        if not ask_yes_no("\nRejouer ? (o/n) : "):
            print("\nMerci d'avoir joué !")
            break

        # Keep the names or prompt again
        if not ask_yes_no("\nGarder les mêmes noms ? (o/n) : "):
            player_1 = input("Nouveau pseudo Joueur 1 : ").strip() or "Joueur 1"
            player_2 = input("Nouveau pseudo Joueur 2 : ").strip() or "Joueur 2"


# Entry point
if __name__ == "__main__":
    orchestrator()
