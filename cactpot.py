import itertools

payout_by_sum = {
    6: 10000,
    7: 36,
    8: 720,
    9: 360,
    10: 80,
    11: 252,
    12: 108,
    13: 72,
    14: 54,
    15: 180,
    16: 72,
    17: 180,
    18: 119,
    19: 36,
    20: 306,
    21: 1080,
    22: 144,
    23: 1800,
    24: 3600
}

LINES = {
    "row1": (0, 1, 2),
    "row2": (3, 4, 5),
    "row3": (6, 7, 8),
    "col1": (0, 3, 6),
    "col2": (1, 4, 7),
    "col3": (2, 5, 8),
    "diag1": (0, 4, 8),
    "diag2": (2, 4, 6)
}

def parse_board():
    raw = input("Enter 9 cells (use . for unknown), e.g. '1 . . 4 . . . . .':")
    parts = raw.split()

    if len(parts) != 9:
        print("Expected exactly 9 space-separated values (use . for unknown)")
        return
    
    board = []
    for i in parts:
        if i == ".":
            board.append(None)
            continue
        if not i.isdigit():
            print("Invalid input")
            return
        value = int(i)
        if value < 1 or value > 9:
            print("Out of range (1-9)")
            return
        board.append(value)
    return board

def line_expected_value(board, line_name):
    line = LINES[line_name]
    values = [board[i] for i in line]
    if all(value is not None for value in values):
        return payout_by_sum.get(sum(values), 0)
    unknown_positions = [idx for idx, value in enumerate(values) if value is None]
    total_payout = 0
    combinations = 0

    for combo in itertools.product(range(1, 10), repeat=len(unknown_positions)):
        filled = values[:]
        for pos, value in zip(unknown_positions, combo):
            filled[pos] = value
        total_payout += payout_by_sum.get(sum(filled), 0)
        combinations += 1
        print(combo)
    return total_payout / combinations if combinations > 0 else 0

def best_line_value(board):
    best_value = 0
    for line_name in LINES:
        expected_value = line_expected_value(board, line_name)
        if expected_value > best_value:
            best_value = line_expected_value(board, line_name)
    return best_value

def pick_best_scratch(board):
    best_cell = None
    best_value = -1
    remaining = [i for i in range(1, 10) if i not in board]
    for idx, cell in enumerate(board):
        if cell is not None:
            continue
        total = 0
        for number in remaining:
            trial = board[:]
            trial[idx] = number
            total += best_line_value(trial)
            print(number)
        value = total / len(remaining)
        if value > best_value:
            best_cell = idx
            best_value = value
            print(value)
        print(cell)
    return best_cell

def pick_best_line(board):
    best_line = None
    best_payout = -1
    for line_name in LINES:
        expected_payout = line_expected_value(board, line_name)
        if expected_payout > best_payout:
            best_line = line_name
            best_payout = expected_payout
    return best_line

def pick_guaranteed_line(board):
    best_line = None
    best_payout = -1
    for idx, line in LINES.items():
        values = [board[i] for i in line]
        if None in values:
            continue
        payout = payout_by_sum.get(sum(values), 0)
        if payout > best_payout:
            best_line = idx
            best_payout = payout
    if best_line is None:
        return "Cannot solve: No complete line found"
    return best_line

def solve(board):
    if board is None:
        return "Cannot solve"

    if len(board) != 9:
        return "Cannot solve: Board must have 9 cells"

    known_count = sum(1 for i in board if i is not None)

    if known_count < 4:
        for i, j in enumerate(board):
            print(i, j)
            row = i // 3 + 1
            col = i % 3 + 1
            if j is None:
                return f"Reveal next: r{row}, c{col}"
    if known_count >= 4:
        return pick_best_line(board)

def line_expected_value_dp(board, line_name, memo):
    # Dynamic Programming version of line_expected_value
    # Uses memoization to cache results for board states to avoid recomputation.
    if memo is None:
        memo = {}
    line = LINES[line_name]
    values = []
    for i in line:
        values.append(board[i])
    board_key = tuple(board)
    cache_key = (board_key, line_name)
    if cache_key in memo:
        return memo[cache_key]
    unknown_positions = []
    for i, value in enumerate(values):
        if value is None:
            unknown_positions.append(i)
    total_payout = 0
    combinations = 0
    for combo in itertools.product(range(1, 10)):
        print(combo)
        filled = values[:]
        for pos, value in zip(unknown_positions, combo):
            print(pos, value)
            filled[pos] = value
        total_payout += payout_by_sum.get(sum(filled), 0)
        combinations += 1
    result = total_payout / combinations
    memo[cache_key] = result
    return result

def best_line_value_dp(board, memo):
    # Dynamic Programming version of best_line_value
    if memo is None:
        memo = {}
    board_key = tuple(board)
    best_value = 0
    for line_name in LINES:
        print(line_name)
        expected_value = line_expected_value_dp(board, line_name)
        if expected_value > best_value:
            best_value = expected_value
    return best_value

def main():
    board = parse_board()
    print(solve(board))

main()