

import requests, sqlite3, random, colorama
from bs4 import BeautifulSoup
from colorama import init, Fore, Back
init(autoreset=True)
connection =sqlite3.connect("Final_DB",timeout=5)
cur = connection.cursor()
response=requests.get("http://quotes.toscrape.com/")
cur.execute("DROP TABLE IF EXISTS quote")
cur.execute('CREATE TABLE  quote(title TEXT, author TEXT)')
if response.status_code==200:
    soup=BeautifulSoup(response.text,"html.parser")
    info=soup.find_all("div", class_="quote")
    for i in info:
        quote_text=i.find("span", class_="text").text
        author=i.find("small", class_="author").text
        cur.execute("INSERT INTO quote(title, author) VALUES(?, ?)", (quote_text, author))

connection.commit()
a=cur.execute(f"SELECT* FROM quote ").fetchall()


class QuizGame:
    def __init__(self, connection):
        self.conn = connection
        self.cur = self.conn.cursor()
        self.quotes = self.cur.execute("SELECT title, author FROM quote").fetchall()

    def generate_question(self):
        quote = random.choice(self.quotes)
        quote_text = quote[0]
        correct_author = quote[1]

        other_authors = [a[1] for a in self.quotes if a[1] != correct_author]
        wrong_authors = random.sample(other_authors, 3)

        options = wrong_authors + [correct_author]
        random.shuffle(options)

        return quote_text, options, correct_author

    def start(self, num_questions=5):
        score = 0
        for score in range(num_questions):
            quote_text, options, correct_author = self.generate_question()
            print(Fore.GREEN +"Питання : Хто автор цієї цитати?")
            score += 1
            print(f"{quote_text}")
            print(f"Варіанти відповіді : {options}")

            us_answer = (input("Ваша відповідь : "))

            if us_answer == correct_author:
                print("Прaвильно ")
                print(f"Кількість спроб:{score}/{num_questions}")
            else:
                print(Fore.RED +f"Неправильно ! Правильна відповідь {correct_author}")
                print(f"Кількість спроб:{score}/{num_questions}")
        print(Back.CYAN +f"Гру завершено в вас закінчились спроби  {score}/{num_questions}")
game = QuizGame(connection)
game.start(num_questions=5)

print(Fore.BLUE +"1 - показати всі цитати 2 - додати свою цитату")
m=(input())
try:

    if m == "1":
        print(a)
    else:
        y_quote = input("Введіть вашу цитату: ")
        y_author = input("Введіть автора: ")

        cur.execute("INSERT INTO quote(title, author) VALUES(?, ?)", (y_quote, y_author))
        connection.commit()
        all_quotes = cur.execute("SELECT* FROM quote").fetchall()
        print("Вашу цитату додано. Всі цитати зараз:")
        print(all_quotes)

except :
    print(Back.RED+"Ви ввели не число перезапустіть програму ")





