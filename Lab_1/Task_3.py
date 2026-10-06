while True:
    product_name = input("Введіть назву товару")
    price = int(input ("Введіть ціну товару"))
    is_sale = input ("Чи є товар акційним?").lower() == "так"
    is_available = input ("Чи є в наявності?").lower() == "так"

    if not is_available:
        print(f"Товар {product_name} відсутній")
    else:
        if price > 1000:
            category = "Premium"
        elif price <= 500 or is_sale:
            category = "Budget"
        else:
            category = "Standart"
        print (f"Товар {product_name}, Ціна {price}, Категорія {category}")
        again = input("Хочете додати ще один товар?").lower()
        if again != "так":
         print ("Програма завершена")
         break





