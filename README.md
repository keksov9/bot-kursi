keks🇷🇺, [21.01.2026 13:27]
# Telegram Currency Bot (CBR XML)

Учебный Telegram-бот, который показывает курсы валют на текущую дату, используя
официальное XML API Центрального банка Российской Федерации.

## Возможности
- Получение курсов валют с сайта ЦБ РФ (XML)
- Команда /rate <CODE> — курс конкретной валюты (например, USD, EUR)
- Команда /rates — курсы популярных валют (USD, EUR, CNY)
- Работа через Telegram Bot API в режиме polling

## Используемые технологии
- Python 3.11+
- python-telegram-bot
- requests
- XML API ЦБ РФ

## Установка и запуск

1. Создать виртуальное окружение:
   ```bash
   python -m venv venv


python -m venv venv


.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
$env:BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"

python bot.py
