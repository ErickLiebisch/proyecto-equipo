def move_picker(row, col, direction, rows, cols, racks):
    moves = {
        "UP":    (-1, 0),
        "DOWN":  (1, 0),
        "LEFT":  (0, -1),
        "RIGHT": (0, 1)
    }

    dr, dc = moves.get(direction, (0, 0))
    new_row = row + dr
    new_col = col + dc

    if not (0 <= new_row < rows and 0 <= new_col < cols):
        return (row, col)

    if (new_row, new_col) in racks:
        return (row, col)

    return (new_row, new_col)
