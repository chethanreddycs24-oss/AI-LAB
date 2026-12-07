# Program 1: Tic-Tac-Toe (Human = X, Computer = O) using the Minimax algorithm
import math
WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
             (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
             (0, 4, 8), (2, 4, 6)]              # diagonals

def show(b):
    for r in range(0, 9, 3):
        print(" " + " | ".join(b[r:r + 3]))
        if r < 6:
            print("---+---+---")
    print()

def winner(b):
    for i, j, k in WIN_LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, computer_turn):
    w = winner(b)
    if w == "O": return +1      # computer wins
    if w == "X": return -1      # human wins
    if " " not in b: return 0   # draw
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if computer_turn else "X"
            scores.append(minimax(b, not computer_turn))
            b[i] = " "          # undo the move (backtrack)
    return max(scores) if computer_turn else min(scores)

def best_move(b):
    best, move = -math.inf, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)   # human plays next
            b[i] = " "
            if score > best:
                best, move = score, i
    return move

board = [" "] * 9
if __name__ == "__main__":
    print("You are X, computer is O. Squares are numbered 1-9 (row-wise).")
    show(board)
    while True:
        pos = int(input("Your move (1-9): ")) - 1
        if pos not in range(9) or board[pos] != " ":
            print("Invalid move, try again.")
            continue
        board[pos] = "X"
        if winner(board) or " " not in board:
            show(board)
            break
        board[best_move(board)] = "O"
        show(board)
        if winner(board) or " " not in board:
            break
    w = winner(board)
    print(f"{w} wins!" if w else "It's a draw!")
