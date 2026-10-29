start_number = int(input("Введіть початкове число: "))
end_number = int(input("Введіть кінцеве число: "))
lucky_number: int = start_number
while lucky_number <= end_number:
    if lucky_number % 2 != 0:
     lucky_number += 1
     continue
    if lucky_number % 7 == 0 and lucky_number % 3 != 0:
        print(f"Ваше щасливе число: {lucky_number}")
        break
    else:
        lucky_number += 1
else:
       print(f"Вашого щасливого числа в переліку нема:(")