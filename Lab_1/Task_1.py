var_start = 1
var_end = 69
total_sum: int = 0
for number in range(var_start, var_end +1):
    if number % 2 == 0:
        total_sum += number
print("Your sum", total_sum)
