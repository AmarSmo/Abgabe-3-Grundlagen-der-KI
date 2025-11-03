def check_winner(board):
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in win_combos:
        if board[combo[0]] != " " and board[combo[0]] == board[combo[1]] == board[combo[2]]:
            return board[combo[0]]
    return None

def minimax(board, depth, is_maximizing, alpha, beta):
    winner = check_winner(board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif " " not in board:
        return 0

    if is_maximizing:
        best = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                value = minimax(board, depth + 1, False, alpha, beta)
                board[i] = " "
                best = max(best, value)
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                value = minimax(board, depth + 1, True, alpha, beta)
                board[i] = " "
                best = min(best, value)
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best

def best_move(board):
    best_value = -float("inf")
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            value = minimax(board, 0, False, -float("inf"), float("inf"))
            board[i] = " "
            if value > best_value:
                best_value = value
                move = i
    return move

def print_board(board):
    print(board[0]+"|"+board[1]+"|"+board[2])
    print("-+-+-")
    print(board[3]+"|"+board[4]+"|"+board[5])
    print("-+-+-")
    print(board[6]+"|"+board[7]+"|"+board[8])

def main():
    board = [" "] * 9
    while True:
        print_board(board)
        if check_winner(board) or " " not in board:
            break
        player_move = int(input("Dein Zug (0-8): "))
        if board[player_move] == " ":
            board[player_move] = "X"
        else:
            continue
        if check_winner(board) or " " not in board:
            break
        move = best_move(board)
        board[move] = "O"
    print_board(board)
    winner = check_winner(board )
    if winner:
        print("Gewinner:", winner)
    else:
        print("Unntschieden" )

if __name__ == "__main__":
    main()
