import os
import requests
import xml.etree.ElementTree as ET

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"


def get_rates():
    """
    Скачиваем XML с сайта ЦБ и превращаем его в словарь:
    rates["USD"] = (nominal, value)
    где value — рублей за nominal единиц.
    """
    xml_text = requests.get(CBR_URL, timeout=10).text
    root = ET.fromstring(xml_text)

    date = root.attrib.get("Date", "")
    rates = {}

    for v in root.findall("Valute"):
        code = v.findtext("CharCode", "").upper()
        nominal = int(v.findtext("Nominal", "1"))
        value = float(v.findtext("Value", "0").replace(",", "."))
        rates[code] = (nominal, value)

    return date, rates


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Команды:\n"
        "/rate USD — курс валюты\n"
        "/rates — USD, EUR, CNY"
    )


async def rate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Проверяем, что пользователь написал валюту: /rate USD
    if not context.args:
        await update.message.reply_text("Пример: /rate USD")
        return

    code = context.args[0].upper()  # USD, EUR ...

    date, rates = get_rates()

    if code not in rates:
        await update.message.reply_text("Такой валюты нет. Пример: /rate USD")
        return

    nominal, value = rates[code]
    one = value / nominal  # курс за 1 единицу

    await update.message.reply_text(
        f"Дата: {date}\n"
        f"{code}: {one:.4f} RUB за 1"
    )


async def rates(update: Update, context: ContextTypes.DEFAULT_TYPE):
    date, rates = get_rates()

    msg = [f"Дата: {date}"]
    for code in ("USD", "EUR", "CNY"):
        if code in rates:
            nominal, value = rates[code]
            msg.append(f"{code}: {value/nominal:.4f} RUB за 1")

    await update.message.reply_text("\n".join(msg))


def main():
    token = os.getenv("BOT_TOKEN")
    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("rate", rate))
    app.add_handler(CommandHandler("rates", rates))

    app.run_polling()


if __name__ == "__main__":
    main()
