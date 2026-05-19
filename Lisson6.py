
import telebot

bot = telebot.TeleBot("8707420319:AAF6rcHcPidCJcL837em7DE4Gagqzstgl60")

@bot.message_handler(commands=['sarterovka'])
def send_mem(message):
  bot.reply_to(message, f'превет я бот по помоши в убарке мусорра,я создан для  очищение нашей земли  ')
  bot.reply_to(message, f'''вот премер пластик надо выкидовать в в жолтую мусорку вот другие предметы 🟦 Синий — бумага и картон
🟨 Жёлтый — пластик
🟩 Зелёный — стекло
⬜ Серый — металл
🟫 Коричневый — пищевые отходы
⬛ Чёрный — смешанный мусор
🟥 Красный — батарейки, лампочки и другие опасные отходы ''')
  bot.reply_to(message, f'вот один МЕМ про ЭКОЛОГИ        ')
  with open(f'images/111.jpg', 'rb') as f:  
        bot.send_photo(message.chat.id, f)   
bot.polling()