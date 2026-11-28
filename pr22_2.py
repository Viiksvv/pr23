import csv

filename = "table.csv"

try:
    with open(filename, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=",")
        for row in reader:
            print(" | ".join(f"{cell:<15}" for cell in row))
except FileNotFoundError:
    print(f"Файл {filename} не найден. Убедитесь, что он находится в одной папке со скриптом.")
