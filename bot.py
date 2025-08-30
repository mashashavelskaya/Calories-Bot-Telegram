from config import TOKEN

import telebot
import json
import time

from telebot import types

from functions import bot_utils, file_utils



bot = telebot.TeleBot(TOKEN)

num_category_dict = bot_utils.get_num_category_dict()

# Список категорий прод. для выбора
num_categories = bot_utils.get_num_category_list(num_category_dict)

print("BOT IS RUNNING 🚀")


# Команда /start
@bot.message_handler(commands=['start'])
def start(message):
    print(f"User input: {message.text}")

    chat_id = message.chat.id

    # Создать кнопки "Yes!" и "Maybe later"
    markup = bot_utils.create_buttons()

    bot.send_message(chat_id, f"Hello, {message.from_user.first_name}!")

    bot.send_message(chat_id,"This bot will help you <b>discover how many calories contained in different products</b>!\n\n"
                     "Wanna start? 🍎", reply_markup=markup, parse_mode="html")


# Нажили на кнопку YES
@bot.message_handler(func=lambda message: message.text == "Yes!")
def yes(message):
    print(f"User input: {message.text}")
    chat_id = message.chat.id


    bot.send_message(chat_id, "Great! ✅")
    time.sleep(1)
    bot.send_message(chat_id, "Choose <b>category of products</b>:"
                              f"\n\n{num_categories}", parse_mode="html")


# Нажали на кнопку Maybe later
@bot.message_handler(func=lambda message: message.text == "Maybe later")
def no_show_category(message):
    print(f"User input: {message.text}")
    bot.send_message(message.chat.id, "OK! See you next time!")


# Пользователь ввёл корректный номер категории
@bot.message_handler(func=lambda message: message.text in num_categories)
def send_products_from_category(message):

    print(f"User input: {message.text}")

    chat_id = message.chat.id

    # Вычленяем номер категории (число, type = str)
    num_of_category = message.text.strip()

    # Вывод через send_message() первых 20-ти позиций c к-б-ж-у; данные для вывода из json file
    # data/ -> product_categories/
    bot_utils.print_selected_category_data(int(num_of_category), num_category_dict, chat_id, bot)


# Пользователь ввел некоррекный номер
@bot.message_handler(func=lambda message: message.text not in num_categories)
def print_error_msg(message):

    chat_id = message.chat.id

    bot.send_message(chat_id, "You send number out of the list! Try again! 😊")



bot.polling(none_stop=True)