import requests
import os

# Токен и ID берутся из секретов GitHub
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def get_random_wiki_article():
    url = "https://ru.wikipedia.org/w/api.php"
    params = {
        "action": "query", 
        "format": "json", 
        "list": "random",
        "rnnamespace": "0", 
        "rnlimit": "1"
    }
    # Вот та самая хитрость с User-Agent
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        data = response.json()
        if "query" in data and "random" in data["query"]:
            title = data["query"]["random"][0]["title"]
            page_url = f"https://ru.wikipedia.org/wiki/{title.replace(' ', '_')}"
            return title, page_url
    except Exception as e:
        print(f"Ошибка Википедии: {e}")
    return None, None

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    try:
        response = requests.post(url, data=payload, timeout=10)
        print("Сообщение отправлено!")
    except Exception as e:
        print(f"Ошибка Telegram: {e}")

if __name__ == "__main__":
    title, link = get_random_wiki_article()
    if title:
        send_telegram_message(f"📚 Статья дня:\n\n**{title}**\n\n{link}")
    else:
        print("Не удалось получить статью.")
