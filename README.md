# Calorie Bot
> This bot helps you to acknowledge nutrition values of different categories of food

This bot preliminarily parses https://health-diet.ru/table_calorie/ web-page, stores data in html, json and csv files 
for each product group respectively. Then, using collected data, Telegram Bot lets you choose which product group you 
would like to inspect, and sends you several amount of products from this category with their calories value, 
proteins, fats and carbohydrates.

## Structure of the project
```
Calories_Bot/
│
├── bot.py                        # Telegram bot main file
├── parser.py                     # Parser main file
├── config.py                     # Constants and settings
├── functions/
│   ├── bot_utils.py              # functions related to bot work
│   ├── file_utils.py             # functions related to interaction with http, json, csv files
│   ├── http_utils.py             # functions related to process http requests
│   └── parsing_utils.py          # functions related to parser work
│
├── requirements.txt               
└── README.md                       
```


## Installation

1. Install requirements:
```sh
  pip install -r requirements.txt
```

2. Run parser to collect data:
```sh
  python parser.py
```

3. Run the Telegram Bot:
```sh
  python bot.py
```
   


> After installation you'll notice you've got extra directory "data/" in the root of the project
> It contains parsing results that will be used by our Bot:
> 1. all_categories_and_links.json -- json file where the key is product category name and the value is the link to this category
> 2. index.html -- html code of the parsed page https://health-diet.ru/table_calorie/
> 3. product_categories/ -- a directory contains html, csv and json files for each product category.
>     for every item from each category there's name if item and its calories, proteins, fats, carbs.