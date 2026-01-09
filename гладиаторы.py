from time import sleep
from random import randint

class Gladiator:
    def __init__(self, name, hp, armor, damage):
        self.name = name
        self.hp = hp
        self.armor = armor
        self.damage = damage
        print(f'\n Поприветствуйте нового гладиатора: {name}')
        print(self)

    def __str__(self):
        return f' ------------------- \n - Гладиатор {self.name} \n - Жизней: {self.hp} \n - Броня: {self.armor} \n - Урон: {self.damage} \n ------------------- \n'

    def attack(self, enemy):
        print('------АТАКА------')
        print(f'Гладиатор {self.name} атакует Гладиатора {enemy.name}')
        enemy.armor -= self.damage


        if enemy.armor < 0:
            enemy.hp += enemy.armor
            enemy.armor = 0

        if enemy.hp <= 0:
            print(f'Гладиатор {enemy.name} пал от меча Гладиатора {self.name}')
            print('-----------------')

        else:
            print(f'После удара у Гладиатора {enemy.name} осталось {enemy.armor} брони и {enemy.hp} жизней')
            print('-----------------')

    def is_lost(self):
        if self.hp <= 0:
            return True
        else:
            return False


def initialize():
    gladiators = []
    for i in range(2):
        name = input('Введите имя: ')
        hp = int(input('Введите хп: '))
        armor = int(input('Введите бронь: '))
        damage = int(input('Введите силу: '))
        gladiators.append(Gladiator(name, hp, armor, damage))
    return gladiators

gladiators = initialize()

state = True
while state:
    sleep(1)
    number = randint(1, 2)
    one = gladiators[0]
    two = gladiators[1]
    if number == 1:
        one.attack(two)
    else:
        two.attack(one)

    # if one.hp <= 0 or two.hp <= 0:
    #     state = False

    with open('result.txt', 'a', encoding='utf-8') as f:
        if one.is_lost():
            f.write(one.__str__())
        elif two.is_lost():
            f.write(two.__str__())
        else:
            continue

    answer = int(input('Продолжить или нет? (1 - да, 0 - нет): '))
    if answer == 1:
        gladiators = initialize()
    else:
        state = False

