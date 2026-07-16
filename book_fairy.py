#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
КНИЖНАЯ ФЕЯ — текстовый квест
Ты — маленькая фея, живущая в библиотеке.
Твоя миссия — исцелять повреждённые книги, возвращая им утраченные истории.
"""

import random
import time
import os
import sys
import json

# ═══════════════════════════════════════════════════════════════
# УТИЛИТЫ
# ═══════════════════════════════════════════════════════════════

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.03):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def pause():
    input("\n  ── нажми Enter, чтобы продолжить ──")

def colored(text, color):
    colors = {
        'red': '\033[91m', 'green': '\033[92m', 'yellow': '\033[93m',
        'blue': '\033[94m', 'magenta': '\033[95m', 'cyan': '\033[96m',
        'white': '\033[97m', 'bold': '\033[1m', 'dim': '\033[2m',
        'reset': '\033[0m', 'gold': '\033[33m', 'purple': '\033[35m',
    }
    return f"{colors.get(color, '')}{text}{colors['reset']}"

def border(char='═', length=50):
    return char * length

# ═══════════════════════════════════════════════════════════════
# ИГРОВЫЕ ДАННЫЕ
# ═══════════════════════════════════════════════════════════════

COMPANIONS = {
    'книжный_червь': {
        'name': 'Книжный Червь',
        'icon': '🐛',
        'desc': 'Мудрый червь, знающий каждую букву',
        'ability': 'Подсказка при восстановлении текста',
    },
    'книжный_жук': {
        'name': 'Книжный Жук',
        'icon': '🪲',
        'desc': 'Быстрый искатель слов',
        'ability': 'Находит спрятанные слова быстрее',
    },
    'летучая_мышь': {
        'name': 'Летучая Мышь-Библиотекарь',
        'icon': '🦇',
        'desc': 'Хранительница ancient архивов',
        'ability': 'Открывает секретные архивы',
    },
}

SKILL_TREE = {
    'шрифт': {
        'name': 'Шрифт',
        'levels': [
            {'name': 'Разборчивый почерк', 'cost': 1, 'desc': 'Буквы становятся яснее'},
            {'name': 'Каллиграфия', 'cost': 2, 'desc': 'Узнаёшь буквы быстрее'},
            {'name': 'Мастер шрифта', 'cost': 3, 'desc': 'Буквы светятся для тебя'},
        ]
    },
    'переплёт': {
        'name': 'Переплёт',
        'levels': [
            {'name': 'Починка корешка', 'cost': 1, 'desc': 'Обложки чинятся быстрее'},
            {'name': 'Золотое тиснение', 'cost': 2, 'desc': 'Бонус к очкам за обложки'},
            {'name': 'Мастер переплёта', 'cost': 3, 'desc': 'Обложки сами себя чинят'},
        ]
    },
    'сюжет': {
        'name': 'Сюжет',
        'levels': [
            {'name': 'Интуиция', 'cost': 1, 'desc': 'Подсказки о порядке слов'},
            {'name': 'Литературовед', 'cost': 2, 'desc': 'Видишь скрытые связи'},
            {'name': 'Повелитель сюжетов', 'cost': 3, 'desc': 'Знаешь разгадку заранее'},
        ]
    },
}

POTIONS = {
    'инкрустация': {
        'name': 'Инкрустация',
        'icon': '💎',
        'desc': 'Украшает обложку, +10 очков',
        'ingredients': ['блеск', 'серебро'],
    },
    'эссенция': {
        'name': 'Эссенция Сюжета',
        'icon': '✨',
        'desc': 'Ускоряет восстановление',
        'ingredients': ['свет', 'буква', 'перо'],
    },
    'пыльца': {
        'name': 'Пыльца Вдохновения',
        'icon': '🌸',
        'desc': 'Открывает секретные главы',
        'ingredients': ['цветок', 'рассвет', 'мел'],
    },
}

BOOKS = [
    {
        'id': 1,
        'title': 'Сказка о Потерянном Принце',
        'genre': 'Сказка',
        'difficulty': 1,
        'description': 'Вไกล далёком королевстве пропал принц. Сказка разорвана на части...',
        'original_text': [
            'Жил-был принц в высоком замке.',
            'Он любил гулять по саду на закате.',
            'Однажды он нашёл волшебное зеркало.',
            'Зеркало показало ему дальнюю страну.',
            'Принц отправился в путь за горизонт.',
            'Там он встретил дракона и девушку.',
            'Дракон оказался добрым, а девушка — волшебницей.',
            'Вместе они вернулись в замок под звёздами.',
        ],
        'scattered_words': ['принц', 'замок', 'закат', 'зеркало', 'страна', 'горизонт', 'дракон', 'волшебница', 'звёзды'],
        'bonus_ingredients': ['блеск', 'свет'],
    },
    {
        'id': 2,
        'title': 'Детективный Клуб',
        'genre': 'Детектив',
        'difficulty': 2,
        'description': 'В старом особняке пропала ценная книга. Улики разбросаны по всему дому...',
        'original_text': [
            'Детектив Мориarty вошёл в особняк.',
            'На полу лежал разбитый вазон.',
            'Он нашёл отпечаток сапога у окна.',
            'На столе было письмо с угрозой.',
            'В библиотеке полка была пуста.',
            'Детектив нашёл потайной ход за камином.',
            'Там лежала украденная книга.',
            'Вором оказала библиотекарша Маргарет.',
        ],
        'scattered_words': ['детектив', 'особняк', 'вазон', 'отпечаток', 'письмо', 'библиотека', 'камин', 'Маргарет'],
        'bonus_ingredients': ['буква', 'перо'],
    },
    {
        'id': 3,
        'title': 'Звёздный Дневник',
        'genre': 'Фантастика',
        'difficulty': 3,
        'description': 'Космонавт записывал наблюдения, но дневник повреждён солнечным ветром...',
        'original_text': [
            'День 1: Запуск прошёл идеально.',
            'День 5: Земля стала точкой в иллюминаторе.',
            'День 12: Мы вошли в туманность.',
            'День 20: Обнаружена станция пришельцев.',
            'День 25: Пришельцы дружелюбны.',
            'День 30: Они показали нам карту галактики.',
            'День 40: Обратный путь звёздами.',
            'День 50: Дома. Земля никогда не была такой beautiful.',
        ],
        'scattered_words': ['запуск', 'туманность', 'пришельцы', 'галактика', 'звёзды', 'дом', 'Земля', 'красивой'],
        'bonus_ingredients': ['цветок', 'рассвет'],
    },
    {
        'id': 4,
        'title': 'Код да Винчи',
        'genre': 'Приключения',
        'difficulty': 4,
        'description': 'В картинах да Винчи зашифровано послание. Разгадай код!',
        'original_text': [
            'Мона Лиза хранит секрет в улыбке.',
            'Последняя Вечеря — карта переходов.',
            'Витрувианский человек — ключ к пропорциям.',
            'Левая рука указывает на вход.',
            'Зеркальное отражение — начало пути.',
            'Числа Фибоначчи откроют замок.',
            'За последней картиной — сокровище.',
            'Но остерегайся ловушек Леонардо.',
        ],
        'scattered_words': ['улыбка', 'карта', 'пропорции', 'зеркало', 'числа', 'сокровище', 'ловушки', 'Леонардо'],
        'bonus_ingredients': ['мел', 'блеск'],
    },
    {
        'id': 5,
        'title': 'Тайна Старого Замка',
        'genre': 'Ужасы',
        'difficulty': 5,
        'description': 'В старом замке буквы исчезают с каждой страницой. Спаси книгу, пока не поздно!',
        'original_text': [
            'Полночь. Замок молчит.',
            'Только ветер стучит в окна.',
            'Канделябр мерцает зелёным.',
            'На стене — тени без хозяев.',
            'Дверь в библиотеку скрипит.',
            'Страницы пусты. Буквы ушли.',
            'Только одна фраза осталась.',
            '«Фея, спаси наш мир от тьмы».',
        ],
        'scattered_words': ['полночь', 'ветер', 'канделябр', 'тени', 'библиотека', 'буквы', 'фраза', 'тьма'],
        'bonus_ingredients': ['свет', 'цветок'],
    },
]

DAILY_QUESTS = [
    'Восстанови 2 сказки',
    'Свари зелье Эссенции',
    'Найди 5 спрятанных слов',
    'Почини 3 обложки',
    'Открой секретную главу',
    'Победи книжного червя в猜谜',
    'Напиши 10 слов без ошибок',
]

# ═══════════════════════════════════════════════════════════════
# ИГРОВЫЕ КЛАССЫ
# ═══════════════════════════════════════════════════════════════

class Fairy:
    """Класс феи-игрока"""
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.xp = 0
        self.xp_to_next = 10
        self.score = 0
        self.mana = 100
        self.max_mana = 100
        self.companion = None
        self.skills = {
            'шрифт': 0,
            'переплёт': 0,
            'сюжет': 0,
        }
        self.potions = {
            'инкрустация': 0,
            'эссенция': 0,
            'пыльца': 0,
        }
        self.ingredients = {}
        self.books_healed = []
        self.books_failed = []
        self.daily_quest = None
        self.daily_done = False

    def gain_xp(self, amount):
        self.xp += amount
        leveled = False
        while self.xp >= self.xp_to_next:
            self.xp -= self.xp_to_next
            self.level += 1
            self.xp_to_next = int(self.xp_to_next * 1.5)
            self.max_mana += 10
            self.mana = self.max_mana
            leveled = True
        return leveled

    def use_mana(self, amount):
        if self.mana >= amount:
            self.mana -= amount
            return True
        return False

    def heal_mana(self, amount):
        self.mana = min(self.max_mana, self.mana + amount)

    def has_skill(self, skill, level):
        return self.skills.get(skill, 0) >= level

    def upgrade_skill(self, skill):
        tree = SKILL_TREE[skill]
        current = self.skills[skill]
        if current >= len(tree['levels']):
            return False, 'Навык уже максимальный!'
        next_level = tree['levels'][current]
        if self.score < next_level['cost']:
            return False, f"Нужно {next_level['cost']} очков!"
        self.score -= next_level['cost']
        self.skills[skill] += 1
        return True, f"Навык «{next_level['name']}» изучён!"

    def brew_potion(self, potion_key):
        potion = POTIONS[potion_key]
        for ing in potion['ingredients']:
            if self.ingredients.get(ing, 0) <= 0:
                return False, f"Нет ингредиента: {ing}"
        for ing in potion['ingredients']:
            self.ingredients[ing] -= 1
        self.potions[potion_key] += 1
        return True, f"Сварено зелье «{potion['name']}»!"

    def status_bar(self):
        bar_len = 20
        mana_filled = int(self.mana / self.max_mana * bar_len)
        mana_bar = '█' * mana_filled + '░' * (bar_len - mana_filled)
        xp_filled = int(self.xp / self.xp_to_next * bar_len)
        xp_bar = '█' * xp_filled + '░' * (bar_len - xp_filled)

        comp = 'нет'
        if self.companion:
            c = COMPANIONS[self.companion]
            comp = f"{c['icon']} {c['name']}"

        return f"""
{colored(border('─', 50), 'dim')}
  {colored('🧚', 'magenta')} {colored(self.name, 'bold')}  │  Ур. {self.level}  │  Очки: {self.score}
  {colored('MP', 'cyan')} [{mana_bar}] {self.mana}/{self.max_mana}
  {colored('XP', 'green')} [{xp_bar}] {self.xp}/{self.xp_to_next}
  Компаньон: {comp}
{colored(border('─', 50), 'dim')}"""


class Book:
    """Класс книги"""
    def __init__(self, data):
        self.id = data['id']
        self.title = data['title']
        self.genre = data['genre']
        self.difficulty = data['difficulty']
        self.description = data['description']
        self.original_text = data['original_text']
        self.scattered_words = list(data['scattered_words'])
        self.bonus_ingredients = data['bonus_ingredients']
        self.recovered = []
        self.damaged = list(data['original_text'])

    def get_display(self):
        lines = []
        for i, line in enumerate(self.original_text):
            if i in self.recovered:
                lines.append(colored(f"  {i+1}. {line}", 'green'))
            else:
                lines.append(colored(f"  {i+1}. {'▓' * len(line)}", 'red'))
        return '\n'.join(lines)


# ═══════════════════════════════════════════════════════════════
# ИГРОВЫЕ СЦЕНЫ
# ═══════════════════════════════════════════════════════════════

def show_intro():
    clear()
    print(colored("""
    ╔══════════════════════════════════════════════════╗
    ║                                                  ║
    ║          ✦  К Н И Ж Н А Я   Ф Е Я  ✦           ║
    ║                                                  ║
    ║       Исцеляй книги. Возвращай истории.          ║
    ║                                                  ║
    ╚══════════════════════════════════════════════════╝
    """, 'magenta'))
    slow_print("  В далёкой библиотеке, где полки уходят в небеса,", 0.02)
    slow_print("  живут маленькие феи — хранители книг.", 0.02)
    slow_print("  Но однажды тёмная сила повредила книги...", 0.02)
    slow_print("  Истории разорваны, буквы разлетелись.", 0.02)
    slow_print("  Только ты можешь восстановить их!", 0.02)
    print()
    pause()


def choose_name():
    clear()
    print(colored("  🧚 Как зовут фею?", 'cyan'))
    print()
    name = input("  Имя: ").strip()
    if not name:
        name = 'Люминэ'
    return name


def choose_companion(fairy):
    clear()
    print(colored("  🧚 Выбери компаньона!", 'cyan'))
    print()
    options = list(COMPANIONS.keys())
    for i, key in enumerate(options, 1):
        c = COMPANIONS[key]
        print(f"  {colored(str(i), 'yellow')}. {c['icon']} {colored(c['name'], 'bold')}")
        print(f"     {c['desc']}")
        print(f"     {colored('Умение:', 'dim')} {c['ability']}")
        print()
    while True:
        choice = input("  Выбор (номер): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            fairy.companion = options[int(choice)-1]
            c = COMPANIONS[fairy.companion]
            print(f"\n  {c['icon']} {c['name']} присоединился к тебе!")
            pause()
            return
        print(colored("  Неверный выбор!", 'red'))


def main_menu(fairy):
    clear()
    print(fairy.status_bar())
    print()
    print(colored("  ╔═══════════════════════════════════╗", 'cyan'))
    print(colored("  ║        ГЛАВНОЕ МЕНЮ              ║", 'cyan'))
    print(colored("  ╠═══════════════════════════════════╣", 'cyan'))
    print(colored("  ║  1. 📚 Библиотека (играть)       ║", 'cyan'))
    print(colored("  ║  2. 🧪 Зельеварение              ║", 'cyan'))
    print(colored("  ║  3. 📖 Дневник феи               ║", 'cyan'))
    print(colored("  ║  4. 🌳 Дерево навыков            ║", 'cyan'))
    print(colored("  ║  5. 📋 Ежедневное задание        ║", 'cyan'))
    print(colored("  ║  6. 💾 Сохранить и выйти         ║", 'cyan'))
    print(colored("  ╚═══════════════════════════════════╝", 'cyan'))
    print()

    choice = input("  Выбор: ").strip()
    return choice


def library_screen(fairy):
    clear()
    print(colored("  📚 БИБЛИОТЕКА", 'cyan'))
    print(colored("  " + border('─', 46), 'dim'))
    print()

    for i, book in enumerate(BOOKS, 1):
        status = colored("✓ пройдена", 'green') if book['id'] in fairy.books_healed else \
                 colored("✗ неудача", 'red') if book['id'] in fairy.books_failed else \
                 colored("● доступна", 'yellow')
        stars = '⭐' * book['difficulty']
        print(f"  {colored(str(i), 'yellow')}. {colored(book['title'], 'bold')}")
        print(f"     Жанр: {book['genre']}  │  Сложность: {stars}  │  {status}")
        print(f"     {colored(book['description'], 'dim')}")
        print()

    print(f"  {colored('0', 'yellow')}. Назад")
    print()

    choice = input("  Выберите книгу: ").strip()
    if choice == '0':
        return None
    if choice.isdigit() and 1 <= int(choice) <= len(BOOKS):
        return BOOKS[int(choice)-1]
    return None


def play_book(fairy, book_data):
    book = Book(book_data)
    clear()
    print(colored(f"  📖 {book.title}", 'bold'))
    print(colored(f"  Жанр: {book.genre}  │  Сложность: {'⭐' * book.difficulty}", 'dim'))
    print()
    slow_print(f"  {book.description}", 0.02)
    print()
    slow_print("  Слова разлетелись! Нужно восстановить текст.", 0.02)
    slow_print("  Используй подсказки и вспоминай сюжет!", 0.02)
    pause()

    score_earned = 0
    mistakes = 0
    hints_used = 0
    max_mistakes = 3

    for round_num in range(len(book.original_text)):
        clear()
        print(colored(f"  📖 {book.title}  —  Строка {round_num+1}/{len(book.original_text)}", 'bold'))
        print()

        # Показать текущее состояние
        print(book.get_display())
        print()

        # Правильная строка
        correct = book.original_text[round_num]
        words = correct.split()

        # Перемешать слова
        shuffled = list(words)
        random.shuffle(shuffled)

        # Подсказка от компаньона
        if fairy.companion == 'книжный_червь' and round_num % 2 == 0:
            print(colored(f"  🐛 Червь шепчет: «Начинается на '{correct[0]}'»", 'cyan'))

        # Показать перемешанные слова
        print(colored("  Собери слова в правильном порядке:", 'yellow'))
        print()
        for j, w in enumerate(shuffled, 1):
            print(f"    {colored(str(j), 'yellow')}. {w}")
        print()
        print(colored(f"  Введи порядок цифр через пробел (пример: 1 3 2 4)", 'dim'))
        print(colored(f"  Осталось попыток: {max_mistakes - mistakes}", 'dim'))

        if fairy.has_skill('сюжет', 1) and round_num > 0:
            print(colored(f"  💡 Интуиция: первое слово — «{words[0]}»", 'magenta'))

        answer = input("\n  Порядок: ").strip()

        if not answer:
            print(colored("  Пустой ответ!", 'red'))
            mistakes += 1
            if mistakes >= max_mistakes:
                break
            pause()
            continue

        try:
            indices = [int(x)-1 for x in answer.split()]
            user_words = [shuffled[i] for i in indices if 0 <= i < len(shuffled)]
        except (ValueError, IndexError):
            print(colored("  Неверный формат!", 'red'))
            mistakes += 1
            if mistakes >= max_mistakes:
                break
            pause()
            continue

        if user_words == words:
            book.recovered.append(round_num)
            points = book.difficulty * 5
            if fairy.has_skill('шрифт', 1):
                points += 2
            score_earned += points
            fairy.score += points
            print(colored(f"  ✓ Правильно! +{points} очков", 'green'))
            if fairy.companion == 'книжный_жук':
                if random.random() < 0.3:
                    ing = random.choice(book.bonus_ingredients)
                    fairy.ingredients[ing] = fairy.ingredients.get(ing, 0) + 1
                    print(colored(f"  🪲 Жук нашёл ингредиент: {ing}!", 'cyan'))
        else:
            print(colored("  ✗ Неправильный порядок!", 'red'))
            print(colored(f"  Правильно: {correct}", 'yellow'))
            mistakes += 1
            if fairy.has_skill('сюжет', 2):
                print(colored("  💡 Литературовед подсказал: попробуй снова!", 'magenta'))
                mistakes -= 1

        if mistakes >= max_mistakes:
            break

        pause()

    # Результат
    clear()
    recovered_count = len(book.recovered)
    total = len(book.original_text)
    success = recovered_count >= total - 1

    if success:
        fairy.books_healed.append(book.id)
        fairy.score += book.difficulty * 10
        xp = book.difficulty * 15
        leveled = fairy.gain_xp(xp)

        print(colored("  ╔═══════════════════════════════════╗", 'green'))
        print(colored("  ║     📖 КНИГА ИСЦЕЛЕНА! 📖        ║", 'green'))
        print(colored("  ╚═══════════════════════════════════╝", 'green'))
        print()
        print(f"  Восстановлено: {recovered_count}/{total} строк")
        print(f"  Очки: +{score_earned + book.difficulty * 10}")
        print(f"  Опыт: +{xp}")

        # Собираем ингредиенты
        for ing in book.bonus_ingredients:
            fairy.ingredients[ing] = fairy.ingredients.get(ing, 0) + 1
            print(f"  🧪 Получен ингредиент: {ing}")

        if leveled:
            print(colored(f"\n  🎉 УРОВЕНЬ {fairy.level}! Макс. мана увеличена!", 'yellow'))
    else:
        fairy.books_failed.append(book.id)
        print(colored("  ╔═══════════════════════════════════╗", 'red'))
        print(colored("  ║     📖 КНИГА ПОВРЕЖДЕНА! 📖      ║", 'red'))
        print(colored("  ╚═══════════════════════════════════╝", 'red'))
        print()
        print(f"  Восстановлено: {recovered_count}/{total} строк")
        print(f"  Очки: +{score_earned}")
        print(colored("  Попробуй снова, фея!", 'yellow'))

    pause()


def potion_screen(fairy):
    clear()
    print(colored("  🧪 ЗЕЛЬЕВАРЕНИЕ", 'cyan'))
    print(colored("  " + border('─', 46), 'dim'))
    print()

    print(colored("  Ингредиенты:", 'yellow'))
    if fairy.ingredients:
        for ing, count in fairy.ingredients.items():
            if count > 0:
                print(f"    • {ing}: {count}")
    else:
        print(colored("    Пусто... собирай в книгах!", 'dim'))
    print()

    print(colored("  Зелья:", 'yellow'))
    options = list(POTIONS.keys())
    for i, key in enumerate(options, 1):
        p = POTIONS[key]
        owned = fairy.potions[key]
        has_all = all(fairy.ingredients.get(ing, 0) > 0 for ing in p['ingredients'])
        color = 'green' if has_all else 'red'
        print(f"  {colored(str(i), 'yellow')}. {p['icon']} {colored(p['name'], color)} (×{owned})")
        print(f"     {p['desc']}")
        print(f"     Нужно: {', '.join(p['ingredients'])}")
        print()

    print(f"  {colored('0', 'yellow')}. Назад")

    choice = input("\n  Выбор: ").strip()
    if choice == '0':
        return

    if choice.isdigit() and 1 <= int(choice) <= len(options):
        key = options[int(choice)-1]
        success, msg = fairy.brew_potion(key)
        color = 'green' if success else 'red'
        print(colored(f"\n  {msg}", color))
        pause()


def diary_screen(fairy):
    clear()
    print(colored("  📖 ДНЕВНИК ФЕИ", 'cyan'))
    print(colored("  " + border('─', 46), 'dim'))
    print()

    print(colored("  Статистика:", 'yellow'))
    print(f"    Имя: {fairy.name}")
    print(f"    Уровень: {fairy.level}")
    print(f"    Очки: {fairy.score}")
    print(f"    Книг исцелено: {len(fairy.books_healed)}")
    print(f"    Книг повреждено: {len(fairy.books_failed)}")
    print()

    print(colored("  Зелья:", 'yellow'))
    for key, count in fairy.potions.items():
        if count > 0:
            p = POTIONS[key]
            print(f"    {p['icon']} {p['name']}: {count}")
    print()

    print(colored("  Навыки:", 'yellow'))
    for skill, level in fairy.skills.items():
        tree = SKILL_TREE[skill]
        max_l = len(tree['levels'])
        filled = '●' * level + '○' * (max_l - level)
        print(f"    {tree['name']}: [{filled}]")
    print()

    print(colored("  Исцелённые книги:", 'yellow'))
    if fairy.books_healed:
        for book_id in fairy.books_healed:
            book = next(b for b in BOOKS if b['id'] == book_id)
            print(f"    ✓ {book['title']}")
    else:
        print(colored("    Пока нет...", 'dim'))

    pause()


def skill_tree_screen(fairy):
    clear()
    print(colored("  🌳 ДЕРЕВО НАВЫКОВ", 'cyan'))
    print(colored("  " + border('─', 46), 'dim'))
    print(f"  Очки: {fairy.score}")
    print()

    options = list(SKILL_TREE.keys())
    for i, key in enumerate(options, 1):
        tree = SKILL_TREE[key]
        level = fairy.skills[key]
        max_l = len(tree['levels'])
        print(colored(f"  {i}. {tree['name']}", 'bold'))
        for j, lvl in enumerate(tree['levels']):
            if j < level:
                status = colored(f"  ✓ {lvl['name']}", 'green')
            elif j == level:
                status = colored(f"  → {lvl['name']} ({lvl['cost']} очков)", 'yellow')
            else:
                status = colored(f"    {lvl['name']} (закрыто)", 'dim')
            print(status)
            print(f"      {lvl['desc']}")
        print()

    print(f"  {colored('0', 'yellow')}. Назад")

    choice = input("\n  Изучить навык (номер): ").strip()
    if choice == '0':
        return

    if choice.isdigit() and 1 <= int(choice) <= len(options):
        key = options[int(choice)-1]
        success, msg = fairy.upgrade_skill(key)
        color = 'green' if success else 'red'
        print(colored(f"\n  {msg}", color))
        pause()


def daily_quest_screen(fairy):
    clear()
    print(colored("  📋 ЕЖЕДНЕВНОЕ ЗАДАНИЕ", 'cyan'))
    print(colored("  " + border('─', 46), 'dim'))
    print()

    if fairy.daily_quest is None:
        fairy.daily_quest = random.choice(DAILY_QUESTS)
        fairy.daily_done = False

    quest = fairy.daily_quest
    status = colored("✓ выполнено", 'green') if fairy.daily_done else colored("● в процессе", 'yellow')

    print(f"  Задание: {colored(quest, 'bold')}")
    print(f"  Статус: {status}")
    print()

    if not fairy.daily_done:
        print("  Выполни задание и вернись сюда!")
    else:
        print(colored("  🎉 Награда: +20 очков, +1 зелье", 'green'))
        if not fairy.daily_done:
            fairy.daily_done = True
            fairy.score += 20
            fairy.potions['эссенция'] += 1

    pause()


def save_game(fairy):
    data = {
        'name': fairy.name,
        'level': fairy.level,
        'xp': fairy.xp,
        'xp_to_next': fairy.xp_to_next,
        'score': fairy.score,
        'mana': fairy.mana,
        'max_mana': fairy.max_mana,
        'companion': fairy.companion,
        'skills': fairy.skills,
        'potions': fairy.potions,
        'ingredients': fairy.ingredients,
        'books_healed': fairy.books_healed,
        'books_failed': fairy.books_failed,
        'daily_quest': fairy.daily_quest,
        'daily_done': fairy.daily_done,
    }
    with open('book_fairy_save.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(colored("  💾 Сохранено!", 'green'))


def load_game():
    try:
        with open('book_fairy_save.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        fairy = Fairy(data['name'])
        fairy.level = data['level']
        fairy.xp = data['xp']
        fairy.xp_to_next = data['xp_to_next']
        fairy.score = data['score']
        fairy.mana = data['mana']
        fairy.max_mana = data['max_mana']
        fairy.companion = data['companion']
        fairy.skills = data['skills']
        fairy.potions = data['potions']
        fairy.ingredients = data['ingredients']
        fairy.books_healed = data['books_healed']
        fairy.books_failed = data['books_failed']
        fairy.daily_quest = data.get('daily_quest')
        fairy.daily_done = data.get('daily_done', False)
        return fairy
    except (FileNotFoundError, json.JSONDecodeError):
        return None


# ═══════════════════════════════════════════════════════════════
# ГЛАВНЫЙ ЦИКЛ
# ═══════════════════════════════════════════════════════════════

def main():
    show_intro()

    # Загрузка или создание
    fairy = load_game()
    if fairy:
        clear()
        print(colored(f"  С возвращением, {fairy.name}!", 'green'))
        print(colored(f"  Уровень {fairy.level}  │  Очки: {fairy.score}", 'dim'))
        choice = input("\n  Начать заново? (д/н): ").strip().lower()
        if choice in ('д', 'd', 'да', 'yes', 'y'):
            fairy = None

    if fairy is None:
        name = choose_name()
        fairy = Fairy(name)
        choose_companion(fairy)

    # Главный цикл
    while True:
        choice = main_menu(fairy)

        if choice == '1':
            # Библиотека
            book_data = library_screen(fairy)
            if book_data:
                play_book(fairy, book_data)

        elif choice == '2':
            # Зельеварение
            potion_screen(fairy)

        elif choice == '3':
            # Дневник
            diary_screen(fairy)

        elif choice == '4':
            # Дерево навыков
            skill_tree_screen(fairy)

        elif choice == '5':
            # Ежедневное задание
            daily_quest_screen(fairy)

        elif choice == '6':
            # Сохранить и выйти
            save_game(fairy)
            clear()
            print(colored("  🧚 До встречи, фея!", 'magenta'))
            print(colored("  Пусть книги будут с тобой!", 'dim'))
            print()
            break

        else:
            print(colored("  Неверный выбор!", 'red'))
            time.sleep(0.5)


if __name__ == '__main__':
    main()
