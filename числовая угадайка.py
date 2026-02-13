import random
ran_num = random.randint(1, 100)
total = 0
print("Добро пожаловать в числовую угадайку")
def def_for_fool(num):
    for i in range(1, 101):
        if num == str(i):
            num = int(num)
            return True
        if i == 100 and num != 100:
            return False 
while True:
    user_num = input('Напишите число от 1 до 100: ')
    if def_for_fool(user_num) == False:
        print('А может быть все-таки введем целое число от 1 до 100?')
        continue
    if int(user_num) == ran_num:
        print('Вы угадали, поздравляем!')
        total += 1
        print(f'Ушло попыток: {total}')
        new_game = input("Если хотите продолжить нажмите 'Enter' или напишите 'stop' для завершения : ")
        if new_game == 'stop':
            print('Спасибо за игру!')
            break
        else:
            ran_num = random.randint(1, 100)
            total = 0
            continue
    if int(user_num) > ran_num:
        total += 1
        print('Ваше число меньше загаданного, попробуйте еще разок')
    if int(user_num) < ran_num:
        total += 1
        print('Ваше число больше загаданного, попробуйте еще разок')