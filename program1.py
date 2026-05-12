import re

text_content = """Ковальчук Давид
Kovalchuk David
Найпопулярнішими продуктами корпорації є операційні системи Microsoft Windows та єдиний офісний пакет Microsoft Office.
Microsoft володіє значними компаніями в інших частинах ринку, як от кабельна телевізійна мережа MSNBC, інтернет-портал MSN і мультимедійна енциклопедія Microsoft Encarta."""

filename = "text_data.txt"
with open(filename, "w", encoding="utf-8") as file:
    file.write(text_content)

def custom_sort(word):
    word_lower = word.lower()
    is_cyrillic = bool(re.match(r'^[а-яєіїґ]', word_lower))
    return (0 if is_cyrillic else 1, word_lower)

with open(filename, "r", encoding="utf-8") as file:
    text = file.read()

print("--- Вхідний текст ---")
print(text)
print("-" * 30)

words = re.findall(r'[A-Za-zА-Яа-яЄєІіЇїҐґ_]+', text)

sorted_words = sorted(words, key=custom_sort)

print("--- Відсортований список слів ---")
print(sorted_words)