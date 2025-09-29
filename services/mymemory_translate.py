import requests
from config import MYMEMORY_KEY, MYMEMORY_URL

def translate_text_mymemory(text: str,target_language: str = "en", source_language: str = "ru") -> str:
    """
    Перевод текста через сервис MyMemory.

    Что принимает на вход:
        text (str) – исходный текст для перевода
        target_language (str) – язык перевода (по умолчанию "en")
        source_language (str) – язык исходного текста (по умолчанию "ru")

    Что возвращает:
        str – переведённый текст, либо сообщение об ошибке, если запрос не удался.
    """

    if not MYMEMORY_KEY:
        return "Ошибка: апи-ключ MemoryApi не настроен в .env"
    
    params = {
        "q": text,
        "langpair": f"{source_language}|{target_language}",
        "key": MYMEMORY_KEY,
        "mt": 1 
    }

    try:
        response = requests.get(MYMEMORY_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(data)

        if "responseData" in data and "translatedText" in data["responseData"]:
            return data["responseData"]["translatedText"]
        else:
            return f"Ошибка: неожиданный формат ответа {data}"
    except requests.RequestException as error:
        return f"Ошибка запроса: {error}"

print(translate_text_mymemory("катя", "en", "ru"))


