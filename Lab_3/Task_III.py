transactions = [
{"id": "T001", "item": "Laptop", "quantity": 1, "price": 1200.00, "category":
"Electronics", "customer_id": "C101"},
{"id": "T002", "item": "Mouse", "quantity": 3, "price": 25.50, "category":
"Accessories", "customer_id": "C102"},
{"id": "T003", "item": "Keyboard", "quantity": 2, "price": 75.00, "category":
"Accessories", "customer_id": "C101"},
{"id": "T004", "item": "Laptop", "quantity": 1, "price": 1200.00, "category":
"Electronics", "customer_id": "C103"},
{"id": "T005", "item": "Webcam", "quantity": 5, "price": 40.00, "category":
"Accessories", "customer_id": "C102"}
]

#Task_1
new_transaction = {"id": "T006", "item": "Headphones", "quantity": 2, "price": 50.00, "category": "Accessories", "customer_id": "C104"}
transactions.append(new_transaction)
for tx in transactions:
    if tx["id"] == "T003":
        tx["price"] = 70.00
        print(tx)
        break

print(transactions)

#Task_2
# Множина через set() (бо {} — це словник), щоб автоматично відсіяти дублікати покупців
unique_customers = set()
item_prices = []

# За один прохід заповнюємо множину і збираємо список кортежів (item, price)
for tx in transactions:
    unique_customers.add(tx["customer_id"])
    item_prices.append((tx["item"], tx["price"]))

print(f"Унікальні покупці: {unique_customers}")
print(f"Товари та ціни: {item_prices}")

#Task_3
electronics_qty = 0
for tx in transactions:
    if tx["category"] == "Electronics":
        electronics_qty += tx["quantity"]

print(f"Продано в Electronics: {electronics_qty}")

# Шукаємо індекс потрібної транзакції і зносимо її через pop
for idx, tx in enumerate(transactions):
    if tx["id"] == "T005":
        removed = transactions.pop(idx)
        print(f"Видалена транзакція: {removed}")
        break

#Task_4
# sorted не чіпає оригінал; lambda каже сортувати саме по полю "price" від меншого до більшого
sorted_by_price = sorted(transactions, key=lambda x: x["price"])
top_two = sorted_by_price[:2]

print("Дві найдешевші транзакції:")
for tx in top_two:
    print(f"ID: {tx['id']}, Товар: {tx['item']}, Ціна: {tx['price']}")