def print_board():
    for i in range(0, 9, 3):
        print(f"{board[i]} | {board[i+1]} | {board[i+2]}")
        if i < 6:
            print("-" * 9)

def check_winner():
    for combo in [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != " ":
            return board[combo[0]]
    return None

board = [" "] * 9
current_player = "X"

while True:
    print_board()
    try:
        move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move. Try again.")
            continue
    except ValueError:
        print("Please enter a number between 1 and 9.")
        continue
    
    board[move] = current_player
    winner = check_winner()
    if winner:
        print_board()
        print(f"Player {winner} wins!")
        break
    if " " not in board:
        print_board()
        print("It's a tie!")
        break
    current_player = "O" if current_player == "X" else "X"