ru_en = {}
with open('en-ru.txt', 'r', encoding='utf-8') as file:
    for i in file:
        i = i.strip()
        if not i or '-' not in i:
            continue
        parts = i.split('-')
        en = parts[0].strip()
        ru = [p.strip() for p in parts[1].split(',')]
        for r in ru:
            if r in ru_en:
                if en not in ru_en[r]:
                    ru_en[r].append(en)
            else:
                ru_en[r] = [en]

new_ru_en = dict(sorted(ru_en.items()))

with open('ru-en.txt', 'w', encoding='utf-8') as file:
    for ru, en in new_ru_en.items():
        en = sorted(set(en))
        file.write(f"{ru} – {', '.join(en)}\n")