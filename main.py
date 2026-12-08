import telebot
from telebot.types import LabeledPrice, PreCheckoutQuery
import config, db, texts, keyboards

bot = telebot.TeleBot(config.BOT_TOKEN)
db.init()

@bot.message_handler(commands=['start'])
def start(m):
    user = db.get_user(m.from_user.id)
    args = m.text.split()
    if len(args) > 1 and args[1].isdigit():
        ref_id = int(args[1])
        if ref_id != m.from_user.id:
            db.set_ref(m.from_user.id, ref_id)
            try:
                bot.send_message(ref_id, "👤 По твоей ссылке пришел новый реферал!")
            except:
                pass
    bot.send_message(m.chat.id, texts.WELCOME, reply_markup=keyboards.main_kb(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "guides")
def guides(c):
    bot.answer_callback_query(c.id)
    bot.send_message(c.message.chat.id, texts.GUIDES, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "tools")
def tools(c):
    bot.answer_callback_query(c.id)
    bot.send_message(c.message.chat.id, texts.TOOLS, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "closed_tools")
def closed_tools(c):
    bot.answer_callback_query(c.id)
    bot.send_message(c.message.chat.id, texts.CLOSED_TOOLS, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "buy")
def buy(c):
    bot.answer_callback_query(c.id)
    bot.send_message(c.message.chat.id, texts.PAY_INVOICE, reply_markup=keyboards.buy_kb(), parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "pay_stars")
def pay(c):
    bot.answer_callback_query(c.id)
    prices = [LabeledPrice(label="OSINT Доступ", amount=config.STARS_PRICE)]
    bot.send_invoice(
        chat_id=c.message.chat.id,
        title="OSINT Academy",
        description="Полный доступ к гайдам и инструментам навсегда",
        invoice_payload="osint_access",
        provider_token="",
        currency="XTR",
        prices=prices
    )

@bot.pre_checkout_query_handler(func=lambda query: True)
def pre_checkout(q):
    bot.answer_pre_checkout_query(q.id, ok=True)

@bot.message_handler(content_types=['successful_payment'])
def success(m):
    db.set_paid(m.from_user.id)
    bot.send_message(m.chat.id, f"✅ Оплата прошла! Ссылка на закрытый канал:\n{config.ACCESS_LINK}")

@bot.callback_query_handler(func=lambda call: call.data == "ref")
def ref(c):
    bot.answer_callback_query(c.id)
    user = db.get_user(c.from_user.id)
    bot_username = bot.get_me().username
    text = f"👥 <b>Реферальная система</b>\n\nПриглашай друзей и получай бонусы.\nТвоя ссылка:\n<code>https://t.me/{bot_username}?start={c.from_user.id}</code>\n\nПриглашено: {user[2]}"
    bot.send_message(c.message.chat.id, text, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: call.data == "back")
def back(c):
    bot.answer_callback_query(c.id)
    bot.send_message(c.message.chat.id, "Главное меню:", reply_markup=keyboards.main_kb())

print("Бот запущен...")
bot.infinity_polling()
