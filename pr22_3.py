import csv

source_file = input("Введите имя исходного csv-файла: ")
old_delimiter = input("Введите текущий разделитель в исходном файле: ")
old_encoding = input("Введите текущую кодировку файла: ")

new_encoding = input("Введите новую кодировку: ")
new_delimiter = input("Введите новый разделитель: ")
target_file = input("Введите имя нового файла: ")

try:
    with open(source_file, mode="r", encoding=old_encoding) as infile:
        reader = csv.reader(infile, delimiter=old_delimiter)
        data = list(reader)

    with open(target_file, mode="w", encoding=new_encoding, newline="") as outfile:
        writer = csv.writer(outfile, delimiter=new_delimiter)
        writer.writerows(data)

    print(f"\nФайл успешно перекодирован и сохранён как '{target_file}'.")

except Exception as e:
    print(f"\nПроизошла ошибка при обработке файла: {e}")
