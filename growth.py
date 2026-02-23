def sorted_squared_growth(growthPercentages):
    n = len(growthPercentages)
    result = [0] * n

    left = 0
    right = n - 1
    position = n - 1

    while left <= right:
        if abs(growthPercentages[left]) > abs(growthPercentages[right]):
            result[position] = growthPercentages[left] ** 2
            left += 1
        else:
            result[position] = growthPercentages[right] ** 2
            right -= 1

        position -= 1

    return result