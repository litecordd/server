import os
import re

def rename_in_file(file_path, old_word, new_word):
    """
    Заменяет слово в файле.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        # Заменяем слово с учетом регистра
        new_content = re.sub(re.escape(old_word), new_word, content, flags=re.IGNORECASE)

        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Файл '{file_path}' обновлен.")
    except Exception as e:
        print(f"Ошибка при обработке файла '{file_path}': {e}")

def rename_in_directory(directory, old_word, new_word):
    """
    Рекурсивно проходит по директории и заменяет слово в файлах.
    """
    for root, dirs, files in os.walk(directory):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            # Проверяем расширение файла (можно добавить другие расширения)
            if file_name.endswith(('.txt', '.json', '.yml', '.yaml', '.xml', '.html', '.js', '.css')):
                rename_in_file(file_path, old_word, new_word)

def main():
    # Ввод данных от пользователя
    print ("BridgeStudio by Fhonk9061")
    directory = input("Введите путь к папке с плагинами: ").strip()
    old_word = input("Введите слово, которое нужно заменить: ").strip()
    new_word = input("Введите новое слово: ").strip()

    # Проверка существования директории
    if not os.path.isdir(directory):
        print("Указанная директория не существует.")
        return

    # Запуск замены
    print(f"Начинаем замену '{old_word}' на '{new_word}' в директории '{directory}'...")
    rename_in_directory(directory, old_word, new_word)
    print("Замена завершена.")

if __name__ == "__main__":
    main()