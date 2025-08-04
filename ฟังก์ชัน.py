def sum_of_squares(numbers):
    return sum(x**2 for x in numbers)

list = [50, 500, 5000]

result = sum_of_squares(list)

print("ผลรวมของกำลังสอง:", result)
