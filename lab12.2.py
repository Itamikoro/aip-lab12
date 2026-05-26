import json

with open('spisok.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

print("Добавить новый продукт:")
name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
a = input("В наличии (да/нет): ").lower()
if a == "да":
    available = True
else:
    available = False

new_product = {
    "name": name,
    "price": price,
    "weight": weight,
    "available": available
}

data['products'].append(new_product)

with open('spisok.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, ensure_ascii=False)

print("Обновленный список продуктов:")
for i in data['products']:
    print(f"Название: {i['name']}")
    print(f"Цена: {i['price']}")
    print(f"Вес: {i['weight']}")
    print("В наличии" if i['available'] else "Нет в наличии!")
    print()