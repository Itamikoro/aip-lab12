import json

with open('spisok.json', 'r', encoding='utf-8') as file:
    spisok = json.load(file)

for i in spisok['products']:
    print(f"Название: {i['name']}")
    print(f"Цена: {i['price']}")
    print(f"Вес: {i['weight']}")
    if i['available']:
        print("В наличии")
    else:
        print("Нет в наличии!")
    print()
