TOKEN = "8018027085:AAG0JU8TJdlWS2efxYfR5JkGUM5nKk31A-8"

# Сколько items выгрузить в боте
HOW_MANY_ITEMS_TO_SHOW = 20

# Сколько items из каждой категории записать в html, csv и json files в парсере
HOW_MANY_ITEMS_FROM_EACH_CATEGORY = 50


# страница с категориями продкутоа
URL = "https://health-diet.ru/table_calorie/"

DOMAIN = "https://health-diet.ru"

HEADERS = {
    "Accept": "*/*",
    "User-Agent": ("Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/138.0.0.0 Mobile Safari/537.36")
}

# имя папки где будут храниться множество csv, html, json files для каждой категории
CATEGORIES_DIR_NAME = "product_categories"

DATA_DIR_NAME = "data"

# Когда проходим по словарю для создания html, json, csv files, эти символы заменяем на "_"
SYM_TO_REPLACE = [", ", " ", "-", "'"]

REPLACE = "_"

# Сколько категорий парсим
LENGTH = 40

