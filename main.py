import telebot

TOKEN = '8303065091:AAEh0OuAkZ86D2sLdshyTrr5eZ47myRnmC4'

bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    """
    Функция вызывается, когда пользователь отправляет команду /start.
    Отправляет приветственное сообщение.
    """
    # Получаем имя пользователя
    user_name = message.from_user.first_name

    # Формируем текст приветствия
    welcome_text = f"Привет, {user_name}! 👋\n"
    welcome_text += "Я простой бот."

    # Отправляем сообщение обратно пользователю
    bot.reply_to(message, welcome_text)


def main():
    """
    Основная функция для запуска бота.
    Бесконечно опрашивает серверы Telegram на наличие новых сообщений.
    """
    print("Бот запущен и готов к работе!")
    print("Нажмите Ctrl+C для остановки")

    # Запускаем бота
    bot.infinity_polling()

if __name__ == "__main__":
    main()