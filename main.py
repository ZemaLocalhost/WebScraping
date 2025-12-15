## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Попробуем задавать ключевые слова вводом из консоли
# input_string = input("Введите элементы массива через пробел: ")
# KEYWORDS = input_string.split()

## Ваш код

import requests
import bs4

response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, features='lxml')

articles_block = soup.select_one('div.tm-articles-list')
articles_list = articles_block.select('article.tm-articles-list__item')
# print(articles_list[:3])

for article in articles_list:
    header_2 = article.select_one('a.tm-title__link')
    link = 'https://habr.com' + header_2['href']
    # print(link)
    response = requests.get(link)
    article_soup = bs4.BeautifulSoup(response.text, features='lxml')

    title_header = article_soup.select_one('h1')
    title = title_header.select_one('span').text.strip()

    # Допускаем условность, что первая дата на странице будет датой публикации
    time = article_soup.select_one('time')['datetime']
    text = article_soup.select_one('div.article-body').getText()

    for keyword in KEYWORDS:
        # Если встречаем ключевое слово в заголовке или тексте статьи
        if keyword in text or keyword in title:
            print(f'{time} - {title} - {link}')
            break
