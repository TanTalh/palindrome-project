def is_pal(text):
    if text[::-1].lower() == text.lower():
            if text.isdigit():
                return "Число является палиндромом"
            else:
                return "Слово является палиндромом"
    else:
        if text.isdigit():
            return  "Число не является палиндром"
        else:
            return "Слово не является палиндромом"

print("Привет, это программа создана чтобы определить, является ли слово или число палиндромом.", '1 - проверить.', '2 - что такое палиндром?','3 - завершить программу' , sep='\n' )
def choice():
    while True:
        selected_number = input()
        if selected_number.isdigit():
            if int(selected_number) == 1:
                string = input('введите слово или число для проверки: ')
                print(is_pal(string))

            elif int(selected_number) == 2:
                print("Палиндром — число, буквосочетание, слово или текст, одинаково читающееся в обоих направлениях.")

            elif int(selected_number) == 3:
                break

            else:
                print("Выберите один из предложенных вариантов")
                choice()

        else:
            print("Выберите один из предложенных вариантов")
            choice()
choice()