from bs4 import BeautifulSoup
import lxml
from config import HOW_MANY_ITEMS_FROM_EACH_CATEGORY


def category_name_replace(sym_ls : list, cat_name: str, replace: str):
    """
    Заменяем символы [", ", " ", "-", "'"] в именах категорий на "_"
    """
    for symbol in sym_ls:
        if symbol in cat_name:
            cat_name = cat_name.replace(symbol, replace)

    return cat_name


def get_titles(html_code : str):
    """
    собрать заголовки для csv-таблицы
    """

    soup = BeautifulSoup(html_code, 'lxml')

    table_titles = soup.find("table", class_="mzr-tc-group-table").find("tr").find_all("th")

    csv_table_titles = []

    for table_title in table_titles:
        csv_table_titles.append(table_title.text)


    return tuple(csv_table_titles)


def get_item_nutritions(category_data):
    """
    собрать для csv-таблицы строки вида
    название_продукта - ккал - белки - жиры - углев

    функция вернёт готовый tuple
    """
    row_data = []

    item_all_data = category_data.find_all("td")

    row_data.append(item_all_data[0].find("a").text)

    for item in item_all_data[1:]:
        row_data.append(item.text)


    return tuple(row_data)


def append_to_json_ls(row_data : tuple):
    """
    возвращает собранный dict вида название_прод-к-б-ж-у.
    на каждой итерации добавляем такой словарь в list
    И в конце этот list из dict отправляем в JSON file в папку
    data\\product_categories
    """
    return {
            "title": row_data[0],
            "calories": row_data[1],
            "proteins": row_data[2],
            "fats": row_data[3],
            "carbs": row_data[4]
            }

