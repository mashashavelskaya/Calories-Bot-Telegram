import telebot

from config import DATA_DIR_NAME, CATEGORIES_DIR_NAME, LENGTH, HOW_MANY_ITEMS_TO_SHOW


from functions import file_utils

import telebot

from telebot import types

from pathlib import Path

import os

import json

import time


# Получить dict вида
# число: "имя категории"
def get_num_category_dict():

    # Путь к текущему файлу
    current_file = Path(__file__).resolve()

    # Путь к корню проекта (Calories_Bot)
    project_root = current_file.parent.parent

    # Путь к папке data
    data_folder = project_root / DATA_DIR_NAME

    # Путь к файлу который нужно открыть
    json_file_path = data_folder / "all_categories_and_links.json"

    #filepath = "C:\\Users\\User\\PycharmProject\\Calories_Bot\\data\\all_categories_and_links.json"

    categories = file_utils.read_json(str(json_file_path))

    num_categ_dict = {}

    cnt = 1
    for number, category in enumerate(categories.keys(), start=1):
        num_categ_dict[number] = category
        cnt += 1
        if cnt > LENGTH:
            break


    return num_categ_dict



# Создать строку - список пронумерованных категорий продуктов,
# чтобы выслать её пользователю, если нажили на Yes
def get_num_category_list(num_cat_di: dict):

    msg = ""
    for number, category in num_cat_di.items():
        msg += f"{number}: {category}\n"


    return msg



# Создать кнопки "Yes" и "Maybe Later!"
def create_buttons():
    """
    Сделать кнопки "Yes" и "Maybe later"

    :return: markup object с кнопками
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    button1 = types.KeyboardButton("Yes!")
    button2 = types.KeyboardButton("Maybe later")
    markup.add(button1, button2)

    return markup

# КОгда пользователь ввёл число, вывести имя-к-б-ж-у первых 20 позиций
def print_selected_category_data(cat: int, num_cat_di: dict, chat_id, bot):

    # Загружаем продукты с КБЖУ из JSON file:
    items_from_selected_category = file_utils.read_json(f"{DATA_DIR_NAME}\\{CATEGORIES_DIR_NAME}\\{cat}_{num_cat_di[cat]}.json")

    # Выгрузка первых 20-ти позиций:
    bot.send_message(chat_id, "Great! 🔥")

    time.sleep(1)

    bot.send_message(chat_id, f"Now I'll send first {HOW_MANY_ITEMS_TO_SHOW} positions from <b>{num_cat_di[cat]}</b>"
                              f"\n\nYou can check their nutrition and calories 🔎", parse_mode="html")

    time.sleep(1)
    for item in items_from_selected_category[:HOW_MANY_ITEMS_TO_SHOW]:
        bot.send_message(chat_id, f"<b>{item['title']}</b>\n"
                                  f"Калории: {item['calories']}\n"
                                  f"Белки: {item['proteins']}\n"
                                  f"Жиры: {item['fats']}\n"
                                  f"Углеводы: {item['carbs']}",
                         parse_mode="html"
                         )
        time.sleep(1)

get_num_category_dict()