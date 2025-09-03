import commands
from turtle import*
choice=textinput("Ввод команды","Введите команду:\n"
                                "1-Нарисовать крутую спираль.\n"
                                "2-Посчитать пример.\n"
                                "3-Сыграть мелодию.\n"
                                "4-Перевести слово или фразу\n"
                                "5-Показать погоду.\n"
                                "6-Показать бота.\n"
                                "7-Выход.")

if choice is None:
    exit()
else:
    choice=choice.lower()
while choice!="7" and choice!="выход" and choice is not None:
    if choice is None:
        exit()
    else:
        choice = choice.lower()
    bgcolor("white")
    if choice=="1":
        commands.draw()
    elif choice=="2":
        commands.calculate()
    elif choice=="3":
        commands.music()
    elif choice=="4":
        commands.translate()
    elif choice=="5":
        commands.weather()
    elif choice=="6":
        commands.robot()
    else:
        print("Неизвестная команда,попробуйте ещё раз!")
        commands.t.write("Неизвестная команда,попробуйте ещё раз!",font=("Algerian",14,'normal'))
    choice = textinput("Ввод команды", "Введите команду:\n"
                                       "1-Нарисовать крутую спираль.\n"
                                       "2-Посчитать пример.\n"
                                       "3-Сыграть мелодию.\n"
                                       "4-Перевести слово или фразу\n"
                                       "5-Показать погоду.\n"
                                       "6-Показать бота.\n"
                                       "7-Выход.")
exit()
