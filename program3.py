import json

students_data = {
    "Басараб": ["Денис", "Олександрович", 2007],
    "Шевченко": ["Тарас", "Григорович", 2005],
    "Коваленко": ["Іван", "Петрович", 2006],
    "Ткаченко": ["Марія", "Василівна", 2005],
    "Бойко": ["Олена", "Іванівна", 2004],
    "Мельник": ["Дмитро", "Сергійович", 2006],
    "Поліщук": ["Анна", "Миколаївна", 2005],
    "Кравченко": ["Максим", "Олексійович", 2004],
    "Лисенко": ["Юлія", "Володимирівна", 2005],
    "Гриценко": ["Артем", "Вікторович", 2006]
}

filename = "students.json"

with open(filename, "w", encoding="utf-8") as file:
    json.dump(students_data, file, ensure_ascii=False, indent=4)
print(f"Дані успішно записано у файл {filename}!\n")

# Читання з json файлу
with open(filename, "r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print("Дані, прочитані з файлу:")
for surname, details in loaded_data.items():
    print(f"Прізвище: {surname}, Ім'я: {details[0]}, По батькові: {details[1]}, Рік народження: {details[2]}")