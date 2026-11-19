def create_shopping_list(store_name, *items):
    header = f"{store_name}"
    lines = []

    for index, item in enumerate(items, start=1):
        lines.append(f" {index} {item}")

    shopping_list = "\n".join(lines)
    return header, shopping_list


title, items_list = create_shopping_list("MegaMarket", "milk", "bread", "cheese", "apples")
print(title, items_list, sep="\n---\n")