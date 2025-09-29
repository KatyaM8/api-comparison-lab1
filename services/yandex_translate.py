import requests 
from config import YANDEX_URL, YANDEX_API_KEY, FOLDER_ID


def translate_text_yandex(text: str, target_language: str = "en", source_language: str = "ru") -> str:

    if not YANDEX_API_KEY:
        return "Ошибка: api-ключ не настроен в .env"
    #requests преобразовывает словарь в http запрос
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Api-Key {YANDEX_API_KEY}"
    }

    body = {
        "folderId": FOLDER_ID,
        "sourceLanguageCode": source_language,
        "targetLanguageCode": target_language,
        "texts": [text],
    }

    #response — это объект, который возвращает библиотека requests после выполнения HTTP-запроса.
    #raise_for_status() — быстрый способ проверить:
    #сервер ответил успешно или вернул ошибку

    try:
        response = requests.post(YANDEX_URL, headers=headers, json=body, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["translations"][0]["text"]
    except requests.RequestException as error: #requests.RequestException - класс ошибок, которые может выкинуть библиотека requests(400...,500..., нет инета, таймаут и тд) и сохраняем сам объект ошибки в error
        return f"Ошибка запроса: {error}"


#result = translate_text_yandex("Привет, мир!", target_language="en", source_language="ru")
#print("Результат перевода:", result)