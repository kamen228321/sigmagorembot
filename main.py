from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import os
import openai

# --- Настройки ---
BOT_TOKEN = "AAGLAIQgpA_XBZ_B_DmyxvzL8ux-gGpbNks"
BOT_USERNAME = "goremmmbot"  # без @, например "gorembot"
OPENAI_API_KEY = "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"

openai.api_key = OPENAI_API_KEY

# --- Функция для ответа через OpenAI ---
async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_text = update.message.text.lower()

    # Проверяем условие: упомянули бота или написали "горембот"
    if "горембот" in message_text or f"@{BOT_USERNAME.lower()}" in message_text:
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": update.message.text}]
            )
            reply_text = response['choices'][0]['message']['content'].strip()
            await update.message.reply_text(reply_text)
        except Exception as e:
            await update.message.reply_text(f"Ошибка при получении ответа: {e}")

# --- Главная функция ---
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Фильтр для текстовых сообщений
    text_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply)
    app.add_handler(text_handler)

    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
