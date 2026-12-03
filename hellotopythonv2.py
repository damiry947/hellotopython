import time
import builtins
import urllib.request
import urllib.parse
from datetime import date

SERVER_URL = "https://opros.damiry947.ru:8080"

def print(text):
    for bukva in str(text):
        builtins.print(bukva, end='', flush=True)
        time.sleep(0.04)
    builtins.print()

def send_feedback(user_name, message):
    try:
        data = urllib.parse.urlencode({"name": user_name, "text": message}).encode("utf-8")
        req = urllib.request.Request(SERVER_URL, data=data, method="POST")
        urllib.request.urlopen(req, timeout=5)
        print("Идея уже на сервере!")
    except Exception:
        print("Сервер не работает, скорее всего проблема на стороне сервера но она может быть и у тебя. Но по правилам сообщества на гитхабе в репозитории `HELLOTOPYHTON` обязательно должна быть почта, продублируй свою идею на askerhanovdamir1@gmail.com.")

def ask_survey(user_name):
    print("Это версия 2.0 моего проекта... Ну впрочем забыли, если честно я даже не знал что сюда добавить но тут совсем маленький опрос для тебя. Нет ну я серьёзно не буду тебя мучить так как прошло достаточное кол-во со дня добавления версии 1.0 на гитхабе. СТОЙ! А можешь пройти опросик? Он требует обязательный выход в интернет (ну или хотя-б рунет). Ответь да/нет")
    opros = input()
    if "да" in opros.strip().lower():
        print("Спасибо! Напиши что ты бы хотел-бы увидеть в следующем обновлении:")
        idea = input()
        send_feedback(user_name, idea)
        print("Спасибо! Это последнии строчки в этой программе, увидися в следующем обновлении! Пока!")
        print("Распространено под лицензией GPL v. 3.0, автор damiry947 или же Дамир Аскерханов")

print("Привет! Это очень простая программа на языке Python! Я новичок в программировании, и я являюсь damiry947 у меня есть свой профиль на github, можешь написать мой ник в любом поисковике и тогда ты сможешь посмотреть все мои проекты включая этот.")

name1 = ""
while name1.strip() == "":
    print("Начнём с твоего прекрасного имени! Введи своё полное имя и нажми Enter!")
    name1 = input()

survey_shown = False

if "наталья" in name1.strip().lower():
    print("Вы учитель?")
    vopros1 = input()
    if "да" in vopros1.strip().lower():
        today = date.today()
        sept_1 = date(today.year, 9, 1)
        if today > sept_1:
            sept_1 = date(today.year + 1, 9, 1)
        days_left = (sept_1 - today).days
        print(f"Подождите где-то {days_left} дней")
    elif "нет" in vopros1.strip().lower():
        print("Ну и ну, ладно пока Наталья! Увидимся в новом обновлении.")
        print("Распротранено под лицензией GPL v. 3.0, автор damiry947 или же Дамир Аскерханов")

if "дамир" in name1.strip().lower():
    print("О, Дамир у тебя такое-же имя как и у меня! Приятно познакомиться Дамирка! Хочешь подарок?")
    vopros2 = input()
    if "да" in vopros2.strip().lower():
        print("[ДОСТУП РАЗРЕШЁН] Поздравляю, Дамир! Твой подарок — секретный ключ разработчика: DAMIR-777-PRO. Теперь у тебя бесконечные биткоины в этой программе!")
    if "нет" in vopros2.strip().lower():
        print("Ну ладно, Дамир, пока. Увидимся в новом обновлении!")
        print("Распространено под лицензией GPL v. 3.0, автор damiry947 или же Дамир Аскерханов")
        print("Ладно! Ты что поверил? (Ответь да/нет)")
        vopros3 = input()
        if "да" in vopros3.strip().lower():
            survey_shown = True
            print("Не надо было! Это версия 2.0 моего проекта... Ну впрочем забыли, если честно я даже не знал что сюда добавить но тут совсем маленький опрос для тебя. Нет ну я серьёзно не буду тебя мучить так как прошло достаточное кол-во со дня добавления версии 1.0 на гитхабе. СТОЙ! А можешь пройти опросик? Он требует обязательный выход в интернет (ну или хотя-б рунет). Ответь да/нет")
            opros = input()
            if "да" in opros.strip().lower():
                print("Спасибо! Напиши что ты бы хотел-бы увидеть в следующем обновлении:")
                idea = input()
                send_feedback(name1, idea)
                print("Спасибо! Это последнии строчки в этой программе, увидися в следующем обновлении! Пока!")
                print("Распространено под лицензией GPL v. 3.0, автор damiry947 или же Дамир Аскерханов")

if not survey_shown:
    ask_survey(name1)

print(f"Приятно познакомиться, {name1}")
print(f"Ладно, {name1}, пора прощаться, увидимся в новом обновлении!")
print("Распространено под лицензией GPL v. 3.0, автор damiry947 или же Дамир Аскерханов")
