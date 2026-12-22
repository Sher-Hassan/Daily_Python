def square(number):
    """the number of grains on a given square"""
    if number < 1 or number > 64:
        raise ValueError("square must be between 1 and 64")
        
    return 2 ** (number-1)


def total():
    """the total number of grains on the chessboard"""
    total_sum = 0
    for grains in range(1, 65):
        total_sum += square(grains)

    return total_sum
