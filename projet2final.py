import tkinter as tk
#HUMEN VC HUMEN
def create_board():
    board = []
    for i in  range(6):
        ligne = [0, 0, 0, 0, 0, 0, 0]
        board.append(ligne)
    return board


def drop_piece(board, col, player):
    for i in range(5, -1, -1):
        if board[i][col] == 0:
            board[i][col] = player
            return i
    return None


def is_valid_column(board, col):
    return 0 <= col < 7 and board[0][col] == 0


def win_horizontal(board, row, col, player):
    total = 1
    c = col + 1
    while c < 7 and board[row][c] == player:
        total = total + 1
        c = c + 1
    c = col - 1
    while c >= 0 and board[row][c] == player:
        total = total + 1
        c = c - 1
    return total >= 4


def win_vertical(board, row, col, player):
    total = 1
    r = row + 1
    while r < 6 and board[r][col] == player:
        total = total + 1
        r = r + 1
    r = row - 1
    while r >= 0 and board[r][col] == player:
        total = total + 1
        r = r - 1
    return total >= 4


def win_diagonal1(board, row, col, player):  # diagonale \
    total = 1
    r = row + 1
    c = col + 1
    while r < 6 and c < 7 and board[r][c] == player:
        total = total + 1
        r = r + 1
        c = c + 1
    r = row - 1
    c = col - 1
    while r >= 0 and c >= 0 and board[r][c] == player:
        total = total + 1
        r = r - 1
        c = c - 1
    return total >= 4


def win_diagonal2(board, row, col, player):  # diagonale /
    total = 1
    r = row + 1
    c = col - 1
    while r < 6 and c >= 0 and board[r][c] == player:
        total = total + 1
        r = r + 1
        c = c - 1
    r = row - 1
    c = col + 1
    while r >= 0 and c < 7 and board[r][c] == player:
        total = total + 1
        r = r - 1
        c = c + 1
    return total >= 4


def check_win(board, row, col, player):
    return (win_horizontal(board, row, col, player) or
            win_vertical(board, row, col, player) or
            win_diagonal1(board, row, col, player) or
            win_diagonal2(board, row, col, player))


#-----MINMAX----------------------------------------------------------

def score_window(window):
    score = 0
    ai_count = window.count(2)
    human_count = window.count(1)
    empty_count = window.count(0)

    if ai_count == 3 and empty_count == 1:
        score += 5
    elif ai_count == 2 and empty_count == 2:
        score += 2
    if human_count == 3 and empty_count == 1:
        score -= 5
    elif human_count == 2 and empty_count == 2:
        score -= 2

    return score


def get_all_windows(board):
    windows = []

    for r in range(6):
        for c in range(4):
            window = []
            for i in range(4):
                window.append(board[r][c+i])
            windows.append(window)

    for r in range(3):
        for c in range(7):
            window = []
            for i in range(4):
                window.append(board[r+i][c])
            windows.append(window)

    for r in range(3):
        for c in range(4):
            window = []
            for i in range(4):
                window.append(board[r+i][c+i])
            windows.append(window)

    for r in range(3):
        for c in range(4):
            window = []
            for i in range(4):
                window.append(board[r+3-i][c+i])
            windows.append(window)
    return windows

def check_board_winner(board):
    for r in range(6):
        for c in range(7):

            player = board[r][c]

            if player != 0:
                if check_win(board, r, c, player):
                    return player

    return 0

def h(board):
    winner = check_board_winner(board)

    if winner == 2:
        return 1000

    elif winner == 1:
        return -1000

    else:
        score = 0
        windows = get_all_windows(board)

        for window in windows:
            score += score_window(window)

        # Bonus du centre
        for r in range(6):
            if board[r][3] == 2:
                score += 3
            elif board[r][3] == 1:
                score -= 3

        return score


def valid_columns(board):
    colonnes = []
    for c in range(7):
        if is_valid_column(board, c):
            colonnes.append(c)
    return colonnes

def copy_board(board):
    new_board = create_board()
    for r in range(6):
        for c in range(7):
            new_board[r][c] = board[r][c]
    return new_board


def minmax(board, depth, maximizingPlayer):

    # Condition d'arrêt
    if depth == 0 or check_board_winner(board) != 0:
        return h(board)

    colonnes_valides = valid_columns(board)

    if len(colonnes_valides) == 0:
        return 0

    # L'IA (joueur 2) cherche le score maximum
    if maximizingPlayer:

        maxEval = float("-inf")

        for col in colonnes_valides:

            child = copy_board(board)
            drop_piece(child, col, 2)

            evaluation = minmax(child, depth - 1, False)

            maxEval = max(maxEval, evaluation)

        return maxEval

    # L'humain (joueur 1) cherche le score minimum
    else:

        minEval = float("inf")

        for col in colonnes_valides:

            child = copy_board(board)
            drop_piece(child, col, 1)

            evaluation = minmax(child, depth - 1, True)

            minEval = min(minEval, evaluation)

        return minEval


def best_move_minmax(board, depth):
    best_score = float("-inf")
    best_col = None
    for col in range(7):
        if is_valid_column(board, col):
            child = copy_board(board)          # copie, pour ne pas toucher au vrai plateau
            drop_piece(child, col, 2)          # l'IA (2) essaie ce coup
            score = minmax(child, depth - 1, False)   # puis c'est au tour de l'humain (False = il minimise)
            if score > best_score:
                best_score = score
                best_col = col
    return best_col

def AlphaBeta(board, depth, alpha, beta, maximizingPlayer):
    # Condition d'arrêt
    if depth == 0 or check_board_winner(board) != 0:
        return h(board)

    colonnes_valides = valid_columns(board)

    if len(colonnes_valides) == 0:
        return 0

    # L'IA (joueur 2) cherche le score maximum
    if maximizingPlayer:

        maxEval = float("-inf")

        for col in colonnes_valides:

            child = copy_board(board)
            drop_piece(child, col, 2)

            evaluation = AlphaBeta(child, depth - 1, alpha, beta, False)

            maxEval = max(maxEval, evaluation)
            alpha = max(alpha,evaluation)
            if beta<= alpha:
                break
        return maxEval

    # L'humain (joueur 1) cherche le score minimum
    else:

        minEval = float("inf")

        for col in colonnes_valides:

            child = copy_board(board)
            drop_piece(child, col, 1)

            evaluation = AlphaBeta(child, depth - 1, alpha, beta, True)

            minEval = min(minEval, evaluation)
            beta = min(beta, evaluation)

            # Elagage Alpha-Beta
            if beta <= alpha:
                break

        return minEval

def best_move_alphabeta(board, depth):

    best_score = float("-inf")
    best_col = None

    alpha = float("-inf")
    beta = float("inf")

    for col in valid_columns(board):

        child = copy_board(board)

        drop_piece(child, col, 2)

        score = AlphaBeta(child, depth - 1, alpha, beta, False)

        if score > best_score:
            best_score = score
            best_col = col

        # Mise à jour de alpha
        alpha = max(alpha, best_score)

    return best_col

# INterface graphique

CELL = 90                                    # taille d'une case en pixels
COLORS = {0: "white", 1: "red", 2: "yellow"}  # 0 vide, 1 rouge, 2 jaune
NAMES = {1: "Rouge", 2: "Jaune"}

game_mode = 1  # 1 = Joueur contre Joueur, 2 = Joueur contre Ordinateur
ai_thinking = False
ai_after_id = None

# Variables du jeu (les mêmes que dans ta boucle principale)
board = create_board()
current_player = 1
empty_cells = 42
winner = False


def draw_board():
    """Efface le canevas et redessine chaque case selon la matrice."""
    canvas.delete("all")
    for r in  range(6):
        for c in  range(7):
            x1 = c * CELL + 5
            y1 = r * CELL + 5
            x2 = (c + 1) * CELL - 5
            y2 = (r + 1) * CELL - 5
            canvas.create_oval(x1, y1, x2, y2,
                               fill=COLORS[board[r][c]], outline="navy")


def new_game():
    global board, current_player, empty_cells, winner
    global ai_thinking, ai_after_id

    # Annuler le coup de l'IA s'il est programmé
    if ai_after_id is not None:
        root.after_cancel(ai_after_id)
        ai_after_id = None

    board = create_board()
    current_player = 1
    empty_cells = 42
    winner = False
    ai_thinking = False

    if game_mode == 1:
        label.config(text="Tour du joueur Rouge")
    else:
        label.config(text="À ton tour !")

    draw_board()

# Fonction pour choisir le mode de jeu
def choose_mode(mode):
    global game_mode

    game_mode = mode
    new_game()

def ai_turn():

    global empty_cells, winner, ai_thinking, ai_after_id

    ai_after_id = None

    if game_mode == 2:
        col = best_move_minmax(board, 3)

    elif game_mode == 3:
        col = best_move_alphabeta(board, 3)

    if col is None:
        return

    row = drop_piece(board, col, 2)
    empty_cells -= 1

    winner = check_win(board, row, col, 2)

    draw_board()

    if winner:
        label.config(text="L'ordinateur a gagné !")

    elif empty_cells == 0:
        label.config(text="Match nul !")

    else:
        label.config(text="À ton tour !")

    ai_thinking = False


def on_click(event):

    global current_player, empty_cells, winner
    global ai_thinking, ai_after_id

    # Vérifier si la partie est terminée ou si l'IA réfléchit
    if winner or empty_cells == 0 or ai_thinking:
        return

    # Déterminer la colonne cliquée
    col = event.x // CELL

    if not is_valid_column(board, col):
        return

    # Placer le pion du joueur actuel
    row = drop_piece(board, col, current_player)

    empty_cells -= 1

    # Vérifier si le joueur a gagné
    winner = check_win(board, row, col, current_player)

    draw_board()

    if winner:
        label.config(
            text="Le joueur " + NAMES[current_player] + " a gagné !"
        )

    elif empty_cells == 0:
        label.config(text="Match nul !")

    else:

        # MODE 1 : JOUEUR CONTRE JOUEUR
        if game_mode == 1:

            if current_player == 1:
                current_player = 2
            else:
                current_player = 1

            label.config(
                text="Tour du joueur " + NAMES[current_player]
            )

        # MODE 2 OU 3 : CONTRE UN ORDINATEUR
        elif game_mode == 2 or game_mode == 3:

            ai_thinking = True

            label.config(text="L'ordinateur réfléchit...")

            ai_after_id = root.after(300, ai_turn)

# Création de la fenêtre
root = tk.Tk()
root.title("Puissance 4")

# Choix du mode de jeu
tk.Label(
    root,
    text="Choisissez le mode de jeu :",
    font=("Arial", 14)
).pack(pady=5)

# Joueur contre Joueur
tk.Button(
    root,
    text="Joueur contre Joueur",
    command=lambda: choose_mode(1)
).pack(pady=5)


# Joueur contre Minimax
tk.Button(
    root,
    text="Joueur contre Minimax",
    command=lambda: choose_mode(2)
).pack(pady=5)


# Joueur contre Alpha-Beta
tk.Button(
    root,
    text="Joueur contre Alpha-Beta",
    command=lambda: choose_mode(3)
).pack(pady=5)

label = tk.Label(root, text="", font=("Arial", 14))
label.pack(pady=5)

canvas = tk.Canvas(root, width=7 * CELL, height=6 * CELL, bg="blue")
canvas.pack()
canvas.bind("<Button-1>", on_click)


# Lancement du jeu
new_game()

root.mainloop()