import winsound
import requests
from googletrans import Translator
import random
from time import*
from turtle import *
api_key = "e9091c7b53e643ea41bffc394402b920"
def cloudy():
    t.up()
    t.goto(-50,0)
    t.down()
    t.color("grey")
    t.fillcolor('grey')
    t.begin_fill()
    t.circle(50)
    t.end_fill()
    t.up()
    t.goto(30,0)
    t.down()
    t.begin_fill()
    t.circle(70)
    t.end_fill()
    t.up()
    t.goto(110,0)
    t.down()
    t.begin_fill()
    t.circle(50)
    t.end_fill()

def sun():
    t.up()
    t.speed(10)
    t.goto(0,-50)
    t.down()
    t.color("gold")
    t.begin_fill()
    i=0
    while i < 18:
        t.forward(150)
        t.left(100)
        i = i + 1
    t.end_fill()

def rainy():
    cloudy()
    t.color("blue")
    t.up()
    t.setheading(90)
    t.fd(10)
    t.down()
    t.fd(30)
    t.up()
    t.goto(30,-10)
    t.down()
    t.fd(30)
    t.up()
    t.goto(-50,-10)
    t.down()
    t.fd(30)
    t.up()
    t.goto(-10,-40)
    t.down()
    t.fd(30)
    t.up()
    t.goto(75,-40)
    t.down()
    t.fd(30)

def snowflake():
    t.color('powderblue')
    t.setheading(90)
    for i in range(7):
        t.fd(10)
        t.bk(10)
        t.rt(50)

def snow():
    cloudy()
    t.up()
    t.goto(30,-30)
    t.down()
    snowflake()
    t.up()
    t.goto(110,-30)
    t.down()
    snowflake()
    t.up()
    t.goto(-50,-30)
    t.down()
    snowflake()
    t.up()
    t.goto(-10,-60)
    t.down()
    snowflake()
    t.up()
    t.goto(75,-60)
    t.down()
    snowflake()
    done()

def draw():
    clearscreen()
    bgcolor("black")
    sides=numinput("Ввод сторон.","Введите количество сторон(2-8,9-выход.):",3,2,9)
    while sides!=9 and sides is not None:
        clearscreen()
        for i in range(360):
            t.pencolor(colors[i%len(colors)])
            t.fd(i*3/sides+i)
            t.rt(360/sides+1)
            t.width(i*sides/300)
        sides = numinput("Ввод сторон.", "Введите количество сторон(2-8,9-выход.):", 3, 2, 9)
def calculate():
    clearscreen()
    expression=textinput('Введите пример:',"Введите пример для подсчёта(0-выйти):")
    while expression!="0" and expression is not None:
        clearscreen()
        result=eval(expression)
        t.up()
        t.goto(0,150)
        t.down()
        t.write(f"{expression}={result}",font=("Algerian",20,'normal'))
        expression = textinput('Введите пример:', "Введите пример для подсчёта(0-выйти):")
def music():
    end_time=time()+5
    while time()<end_time:
        freq=random.choice(notes)
        dur=random.choice(durations)
        winsound.Beep(freq,dur)
def translate():
    clearscreen()
    translator=Translator()
    choice=textinput("Ввод языка:","Выберете язык:\n1-русский\n2-английский\n0-выход")
    while choice != "0" and choice is not None:
        if choice=="1":
            src,dest="ru","en"
        elif choice=="2":
            src, dest =  "en","ru"
        else:
            feather()
            clearscreen()
            t.write("Неверный выбор,попробуйте ещё раз.")
            choice = textinput("Ввод языка:", "Выберете язык:\n1-русский\n2-английский\n0-выход")
            continue
        text=textinput("Ввод текста:",f"Введите текст на {'английском'if src=='en' else 'русском'}(0-отмена):")
        if text=="0":
            choice = textinput("Ввод языка:", "Выберете язык:\n1-русский\n2-английский\n0-выход")
            continue
        result=translator.translate(text,src=src,dest=dest)
        feather()
        clearscreen()
        t.write(f"Перевод: {result.text}",font=("Algerian",20,'normal'))
def weather():
    city=textinput("Ввод города:","Введите город:")
    while city!="0" and city is not None:
        city=city.lower()
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&lang=ru&appid={api_key}"
        try:
            data=requests.get(url).json()
            temp=data["main"]["temp"]
            desc=data["weather"][0]["description"]
            icon=data["weather"][0]["main"].lower()
        except Exception as e:
            temp,desc,icon=None,f"Ошибка:{e}",None
        feather()
        text = f"{city}: {desc}, {temp}°C" if temp is not None else desc
        t.goto(-50,150)
        clearscreen()
        t.write(text,font=("Algerian",14,'normal'))
        if icon=="clear":
            sun()
        elif icon=="rain":
            rainy()
        elif icon=="clouds":
            cloudy()
        elif icon=="snow":
            snow()
        city=textinput("Ввод города:","Введите город:")
def robot():
    bgcolor("black")
    pensize(3)
    color("white")
    for i in range(4):
        forward(200)
        left(90)
    up()
    goto(50,120)
    down()
    for i in range(4):
        fd(30)
        lt(90)
    up()
    goto(120,120)
    down()
    for i in range(4):
        fd(30)
        lt(90)
    up()
    goto(50,50)
    down()
    for i in range(2):
        fd(100)
        lt(90)
        fd(20)
        lt(90)
    up()
    goto(90,200)
    down()
    lt(90)
    fd(50)
    rt(90)
    fd(20)
    rt(90)
    fd(50)
def feather():
    t.up()
    t.goto(0,150)
    t.down()
screen=Screen()
t=Turtle()
t.speed(49)
notes=[262,294,330,349,392,440,494]
durations=[200,300,400]
colors=["red","blue","green","pink","gold","purple","violet","lime"]
bgcolor("white")
