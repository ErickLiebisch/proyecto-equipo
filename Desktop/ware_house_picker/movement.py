def move_picker(row, col, direction, rows, cols, racks):

    new_row, new_col = row, col

    if direction == "UP":
        new_row -= 1
    elif direction == "DOWN":
        new_row += 1
    elif direction == "LEFT":
        new_col -= 1
    elif direction == "RIGHT":
        new_col += 1

    # boundary check
    if not (0 <= new_row < rows and 0 <= new_col < cols):
        return (row, col)

    # rack collision check
    if (new_row, new_col) in racks:
        return (row, col)

    return (new_row, new_col)
