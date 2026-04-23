from collections import deque

def get_all_directions(move_step):
    step_x, step_y = move_step
    return [
        (step_x, step_y),
        (step_y, -step_x),
        (-step_x, -step_y),
        (-step_y, step_x)
    ]

def is_move_allowed(row, col, total_rows, total_cols, board, visited):
    return (
        0 <= row < total_rows and
        0 <= col < total_cols and
        board[row][col] == 0 and
        not visited[row][col]
    )

def find_minimum_moves(board, start_cell, end_cell, move_step):
    total_rows = len(board)
    total_cols = len(board[0])
    visited = [[False for _ in range(total_cols)] for _ in range(total_rows)]

    start_row, start_col = start_cell
    end_row, end_col = end_cell

    queue = deque()
    queue.append((start_row, start_col, 0))
    visited[start_row][start_col] = True

    directions = get_all_directions(move_step)

    while queue:
        current_row, current_col, moves_taken = queue.popleft()
        if (current_row, current_col) == (end_row, end_col):
            return moves_taken
        for step_row, step_col in directions:
            next_row = current_row + step_row
            next_col = current_col + step_col
            if is_move_allowed(next_row, next_col, total_rows, total_cols, board, visited):
                visited[next_row][next_col] = True
                queue.append((next_row, next_col, moves_taken + 1))
                
    return -1

def main():
    rows, cols = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(rows)]
    start_cell = tuple(map(int, input().split()))
    end_cell = tuple(map(int, input().split()))
    move_step = tuple(map(int, input().split()))
    result = find_minimum_moves(board, start_cell, end_cell, move_step)
    print(result)
main()
