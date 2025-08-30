import requests
from config import HEADERS

"""
    Получает dict вида "Имя_категории": ссылка
    По каждой ссылке проверяет request status code:

    Если не 200 ОК, то пропускает эту категорию
    
    Возвращает многострочную str из 
    Цифра: Имя_категории
"""
def check_status_code(name, link):

    status_code = requests.get(url=link, headers=HEADERS).status_code

    if status_code != 200:
        print(f"❌ Страница {name} {link} вернула статус {status_code}. Пропускаем эту страницу")

    return status_code == 200