import requests
import json


# Простой анализатор тональности без torch
def analyze_sentiment_simple(text):
    """
    Простой анализатор тональности на основе словаря эмоциональных слов
    """
    # Словари позитивных и негативных слов
    positive_words = {
        'хороший', 'отличный', 'прекрасный', 'замечательный', 'великолепный',
        'классный', 'крутой', 'супер', 'радость', 'счастье', 'любовь',
        'нравится', 'понравилось', 'успех', 'победа', 'лучший', 'красивый'
    }

    negative_words = {
        'плохой', 'ужасный', 'отвратительный', 'неприятный', 'скучный',
        'грустный', 'печаль', 'злость', 'ненависть', 'проблема', 'ошибка',
        'не нравится', 'разочарование', 'провал', 'худший', 'ужас'
    }

    # Приводим текст к нижнему регистру
    text_lower = text.lower()

    # Подсчитываем количество позитивных и негативных слов
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)

    # Определяем тональность
    if positive_count > negative_count:
        return {
            'label': 'POSITIVE',
            'score': positive_count / (positive_count + negative_count + 1)
        }
    elif negative_count > positive_count:
        return {
            'label': 'NEGATIVE',
            'score': negative_count / (positive_count + negative_count + 1)
        }
    else:
        return {
            'label': 'NEUTRAL',
            'score': 0.5
        }


# Пример использования
if __name__ == "__main__":
    texts = [
        "Это отличный и замечательный день!",
        "Это был ужасный и плохой опыт.",
        "Сегодня я сходил в магазин."
    ]

    for text in texts:
        result = analyze_sentiment_simple(text)
        print(f"Текст: {text}")
        print(f"Тональность: {result['label']}, Уверенность: {result['score']:.2f}")
        print("-" * 50)