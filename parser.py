import requests
from bs4 import BeautifulSoup

import lxml

from config import (HEADERS, URL, CATEGORIES_DIR_NAME, TOKEN, DATA_DIR_NAME,
                    DOMAIN, SYM_TO_REPLACE, REPLACE, LENGTH, HOW_MANY_ITEMS_FROM_EACH_CATEGORY)

from functions import file_utils, http_utils, parsing_utils

import json

file_utils.set_dir(DATA_DIR_NAME)

file_utils.set_dir(DATA_DIR_NAME + "\\" + CATEGORIES_DIR_NAME)

# html код странички URL (результат работы GET request)
req = requests.get(URL, headers=HEADERS)

# запись html кода странички в файл для работы из файла в дальнейшем
# (не надо каждый раз делать запрос)
file_utils.write_html(req.text, DATA_DIR_NAME + "\\index.html")

# сохраним html код странички из index.html в переменную src
src = file_utils.read_html(DATA_DIR_NAME + "\\index.html")

soup = BeautifulSoup(src, "lxml")

# list с мета тегами категорий продуктов + ссылки
# типа
# <a class="mzr-tc-group-item-href" href="/base_of_food/food_117741/">Яшкино</a>
all_categories_tags = soup.find_all(class_="mzr-tc-group-item-href")

# словарь вида "Категория: ссылка"
all_categories_and_links_dict = {}

# Заполняем словарь
for category in all_categories_tags:

    cat_name = category.text
    cat_link = DOMAIN + category.get("href")
    # если status code != 200 --> skip
    if not http_utils.check_status_code(cat_name, cat_link):
        continue
    all_categories_and_links_dict[cat_name] = cat_link


# Сохранить полученный словарь в JSON file
file_utils.write_json(all_categories_and_links_dict, DATA_DIR_NAME + "\\all_categories_and_links.json")

# Загрузить файл all_categories_and_links_dict.json в эту переменную
# Словарь вида "Категория": ссылка
all_categories_and_links_dict_downloaded_from_json_file = file_utils.read_json(DATA_DIR_NAME + "\\all_categories_and_links.json")


count = 1

# В папке data\\product_categories\\ запишем csv, json, html файлы для каждой категории продуктов
for category_name, category_link in all_categories_and_links_dict_downloaded_from_json_file.items():

    # Заменим [", ", " ", "-", "'"] символы в именах категорий на "_"
    category_name = parsing_utils.category_name_replace(SYM_TO_REPLACE, category_name, REPLACE)


    category_req = requests.get(url=category_link, headers=HEADERS)

    # Создание html file для текущей категории (html code странички текущ. категории)
    file_utils.write_html(category_req.text, DATA_DIR_NAME + "\\" + CATEGORIES_DIR_NAME+ "\\" +
                          f"{count}_{category_name}.html")


    # html code из только что созданного файла
    category_html_code = file_utils.read_html(DATA_DIR_NAME + "\\" + CATEGORIES_DIR_NAME+ "\\" +
                          f"{count}_{category_name}.html")

    soup = BeautifulSoup(category_html_code, "lxml")


    """
    # 👇🏻👇🏻 Если не заработает, оставлю как было
    # table_titles = soup.find("table", class_="mzr-tc-group-table").find("tr").find_all("th")
    # 
    # single_product_name = table_titles[0].text
    # calories = table_titles[1].text
    # proteins = table_titles[2].text
    # fats = table_titles[3].text
    # carbs = table_titles[4].text
    
    """

    # собираем заголовки для csv таблицы
    # 👇🏻👇🏻 Это вместо кода вверху в docstring
    csv_table_titles = parsing_utils.get_titles(category_html_code)

    # записываем получ. заголовки в csv file:
    file_utils.write_csv(csv_table_titles, DATA_DIR_NAME + "\\" +
                         CATEGORIES_DIR_NAME + "\\" + f"{count}_{category_name}.csv")


    # Создадим JSON file с названием-к-б-ж-у
    prod_category_all_data_json = []

    # Собираем cтроки "название_продкутка-к-б-ж-у"
    prod_category_all_data = soup.find("table", class_="mzr-tc-group-table").find("tbody").find_all("tr")

    # Берём только первые 50 чтобы не перегружать
    for item in prod_category_all_data[:HOW_MANY_ITEMS_FROM_EACH_CATEGORY]:
        """
        item_all_data = item.find_all("td")
        item_name = item_all_data[0].find("a").text
        item_calories = item_all_data[1].text
        item_proteins = item_all_data[2].text
        item_fats = item_all_data[3].text
        item_carbs = item_all_data[4].text
        
        """

        # из каждого item будем получать tuple вида
        # row_data = (назв_продукта,к, б, ж, у)
        row_data = parsing_utils.get_item_nutritions(item)

        # добавляем tuple row_data в data\\product_categories\\**csv.file**
        file_utils.append_csv(row_data, DATA_DIR_NAME + "\\" + CATEGORIES_DIR_NAME + "\\" + f"{count}_{category_name}.csv")

        # добавляем dict c названием-к-б-ж-у в list, который затем запишем в json
        prod_category_all_data_json.append(
            # {
            # "title": row_data[0],
            # "calories": row_data[1],
            # "proteins": row_data[2],
            # "fats": row_data[3],
            # "carbs": row_data[4]
            # }
            #
        parsing_utils.append_to_json_ls(row_data)
        )

    # Запись в json file имя-к-б-ж-у всех прод. категории
    file_utils.write_json(prod_category_all_data_json, DATA_DIR_NAME + "\\" + CATEGORIES_DIR_NAME + "\\" +
                          f"{count}_{category_name}.json")



    print(f"Выполнено {count} из {LENGTH} : {category_name}")
    count += 1

    if count > LENGTH:
        print("ЗАПИСЬ УСПЕШНО ЗАВЕРШЕНА ✅")
        break