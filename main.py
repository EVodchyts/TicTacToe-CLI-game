def draw_board(board):
    print(board[0])
    print(board[1])
    print(board[2])

def move(board):
    while True:
        try:
            row = int(input('Row:'))
            column = int(input('Column:'))
            if row not in (0, 1, 2):
                print('Invalid row!')
                continue
            if column not in (0, 1, 2):
                print('Invalid column!')
                continue
            if board[row][column] != '-':
                print("Cell is occupied. Choose another.")
                continue
            return row, column
        except ValueError:
            print("Input is not a valid number in range 0...2")

def is_winner(moves):
    wins = [
            {(0,0),(0,1),(0,2)}, {(1,0),(1,1),(1,2)}, {(2,0),(2,1),(2,2)},  # рядки
            {(0,0),(1,0),(2,0)}, {(0,1),(1,1),(2,1)}, {(0,2),(1,2),(2,2)},  # стовпці
            {(0,0),(1,1),(2,2)}, {(0,2),(1,1),(2,0)}                        # діагоналі
        ]
    return any(w <= moves for w in wins)

def main():
    board = [['-']*3 for _ in range(3)]
    x_moves, o_moves = set(), set()
    player = 'X'
    
    draw_board(board)

    for turn in range(9):
        row, column = move(board)
        board[row][column] = player
        (x_moves if player == "X" else o_moves).add((row, column))
        draw_board(board)

        moves = x_moves if player == "X" else o_moves
        if len(moves) >= 3 and is_winner(moves):
            print(f'Winner is {player}')
            return
        
        player = 'O' if player == 'X' else 'X'

if __name__ == "__main__":
    main()