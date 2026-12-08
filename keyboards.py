from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_kb():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("💎 КУПИТЬ ПОДПИСКУ (100 ⭐)", callback_data="buy"),
        InlineKeyboardButton("📚 База знаний (Гайды)", callback_data="guides"),
        InlineKeyboardButton("🛠 Инструменты OSINT", callback_data="tools"),
        InlineKeyboardButton("🔞 Закрытые инструменты от Permolov", callback_data="closed_tools"),
        InlineKeyboardButton("👥 Пригласить друга", callback_data="ref"),
        InlineKeyboardButton("💬 Задать вопрос @permolov", url="https://t.me/permolov")
    )
    return kb

def buy_kb():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("⭐ Оплатить 100 Stars", callback_data="pay_stars"),
        InlineKeyboardButton("🔙 Назад в меню", callback_data="back")
    )
    return kb
