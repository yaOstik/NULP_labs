inventory = [
"Laptop:15",
"Monitor:25",
"Keyboard:50",
"Mouse:45",
"Webcam:10",
"Headphones:30",
"Laptop:5" # Дублікат товару, але з іншою партією/кількістю
]

#Task_1
processed_inventory = []
for item in inventory:
    item_save = item.split(":")[0]
    processed_inventory.append(item_save)

print(f"Список назв товарів (нормалізація): {processed_inventory}")

#Task_2
processed_inventory.append("Speaker")
processed_inventory.extend(["Printer", "Scanner"])

print(processed_inventory)

#Task_3
kilkist = processed_inventory.count("Laptop")
processed_inventory.sort()
print(f"Кількість повторень Laptop: {kilkist}")
print(f"Відсортований список: {processed_inventory}")

#Task_4
processed_inventory.remove("Mouse")
del processed_inventory[3]

print(processed_inventory)