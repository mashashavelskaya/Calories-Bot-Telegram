import os
import shutil
import json
import csv


def set_dir(dir_path : str):
    """
    Создание/очистка папки dir_path
    """
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)  # Если папка уже существует — полностью удаляем папку и всё содержимое
    os.makedirs(dir_path)  # Создаём папку dir_path



def write_json(data, file_path : str):
    """
     Запись JSON в файл
    """

    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)



def read_json(file_path : str):
    """
     Чтение JSON из файла
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)



def write_html(data, file_path : str):
    """"
    Запись HTML в файл
    """
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(data)



def read_html(file_path : str):
    """
     Чтение HTML из файла
    """
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def write_csv(row_data : tuple, file_path : str):
    """
    Запись CSV в файл
    """
    with open(file_path, "w", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(row_data)


def append_csv(row_data : tuple, file_path : str):
    """
    Запись CSV в файл в режиме "а"
    """
    with open(file_path, "a", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(row_data)