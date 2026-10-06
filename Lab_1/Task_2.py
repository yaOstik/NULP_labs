var_start = 1
var_end = 69
var_step=1
total_mult=1
for number in range(var_start,var_end+1, var_step):
    if number % 2 == 1:
        total_mult *= number
print("Your mult",total_mult)