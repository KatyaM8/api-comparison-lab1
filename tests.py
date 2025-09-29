from services.yandex_translate import translate_text_yandex
from services.mymemory_translate import translate_text_mymemory


# 1. Простые фразы (бытовые выражения)
SIMPLE_SENTENCES = [
    "Привет, как дела?",
    "Спасибо за помощь.",
    "Где находится ближайшая остановка?",
    "Сколько это стоит?",
]

# 2. Сложные грамматические конструкции
COMPLEX_SENTENCES = [
    "Я вышел из комнаты, чтобы он вошёл.",
    "Если бы я знал об этом раньше, я бы поступил иначе.",
    "Несмотря на дождь, мы решили продолжить прогулку.",
    "Когда он вернулся домой, её уже не было.",
]

# 3. Многозначные слова (проверка контекста)
AMBIGUOUS_SENTENCES = [
    "У него золотые руки.",
    "Она держит слово.",
    "В классе стояла тишина.",
    "У него есть драйв и стремление к успеху.",  # «драйв» может быть energy, drive
    "Ключ от квартиры лежит на столе.",
    "Ключ к задаче — внимательность.", # key = solution / actual key
]

# 4. Пословицы и идиомы
IDIOMS = [
    "Без труда не выловишь и рыбку из пруда.",   # труд = успех
    "Бить баклуши.",
    "Повесить лапшу на уши.",
    "Не всё то золото, что блестит.",  # appearances can be deceiving
    "Лучше синица в руках, чем журавль в небе.", # a bird in the hand
    "Когда рак на горе свистнет.",  # never
]

# 5. Сложные выражения с метафорами
METAPHORS = [
    "Ствол дерева был покрыт мхом.",  
    "Город просыпался вместе с солнцем.",  
    "Его слова были полны яда.",  
    "Она была для него светом в тёмном царстве.",
]


def run_tests(target_language: str = "en", source_language:str="ru"):
    i = 1
    for sentence in IDIOMS:
        print("\nТест", i)
        print("Оригинал:", sentence)

        try:
            yandex_tr = translate_text_yandex(sentence, "en", "ru")
        except Exception as e:
            yandex_tr = "Ошибка: " + str(e)

        try:
            mymemory_tr = translate_text_mymemory(sentence, "en", "ru")
        except Exception as e:
            mymemory_tr = "Ошибка: " + str(e)
        
        print("Яндекс:", yandex_tr)
        print("MyMemory:", mymemory_tr)

        i = i + 1   # руками увеличиваем счётчик

if __name__ == "__main__":
    run_tests()

