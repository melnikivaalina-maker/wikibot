import requests
import os

# Токен и ID берутся из секретов GitHub
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def get_random_wiki_article():
    # Используем другой, более простой адрес Википедии
    url = "https://ru.wikipedia.org/api/rest_v1/page/random/summary"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        
        # Если статья нашлась
        if "title" in data and "content_urls" in data:
            title = data["title"]
            page_url = data["content_urls"]["desktop"]["page"]
            return title, page_url
    except Exception as e:
        print(f"Ошибка Википедии: {e}")
    return None, None

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    try:
        for user_id in CHAT_ID.split(','):
            payload = {"chat_id": user_id.strip(), "text": text}
            requests.post(url, data=payload, timeout=10)
        print("Сообщения отправлены!")
    except Exception as e:
        print(f"Ошибка Telegram: {e}")

if __name__ == "__main__":
    title, link = get_random_wiki_article()
    if title:
        send_telegram_message(f"📚 Статья дня:\n\n**{title}**\n\n{link}")
    else:
        print("Не удалось получить статью.")
