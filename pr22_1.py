import csv

n = int(input("Введите количество контактов: "))

with open("contacts.csv", mode="w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["name", "contact"])

    for i in range(n):
        print(f"\nКонтакт №{i + 1}:")
        name = input("Введите название контакта: ")
        contact = input("Введите контакт (телефон, email и т. д.): ")
        writer.writerow([name, contact])

print("\nДанные успешно сохранены в файл contacts.csv")
