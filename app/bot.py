import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.config import load_settings
from app.catalog import PLANS, SUPPORTED_CLIENTS, EXTRA_MEMBER_PRICE_RUB
from app.db import init_db, upsert_user, latest_subscription

settings = load_settings()
bot = Bot(settings.bot_token)
dp = Dispatcher()

def menu():
    kb = InlineKeyboardBuilder()
    for label, action in [
        ("💳 Купить подписку", "catalog"),
        ("👤 Моя подписка", "my_sub"),
        ("➕ Дополнительные пользователи", "extra"),
        ("📱 Как подключиться", "clients"),
        ("🆘 Поддержка", "support"),
    ]:
        kb.button(text=label, callback_data=action)
    kb.adjust(1)
    return kb.as_markup()

@dp.message(CommandStart())
async def start(message: Message):
    upsert_user(settings.database_path, message.from_user.id, message.from_user.username)
    await message.answer(
        "🛡️ Добро пожаловать в SHADOW VPN!\\n\\n"
        "Выберите действие в меню. Сейчас бот в тестовом режиме: оплата и выдача настоящих "
        "VPN-ссылок ещё не подключены.",
        reply_markup=menu()
    )

@dp.callback_query(F.data == "catalog")
async def catalog(callback: CallbackQuery):
    kb = InlineKeyboardBuilder()
    for code, plan in PLANS.items():
        kb.button(text=f"{plan.title} — {plan.price_rub} ₽", callback_data=f"buy:{code}")
    kb.adjust(1)
    details = "\\n".join(
        f"• {p.title}: {p.price_rub} ₽, {p.duration_days} дней, {p.countries} стран"
        for p in PLANS.values()
    )
    await callback.message.answer(
        "Тарифы SHADOW VPN:\\n" + details +
        "\\n\\nПлатёжная система пока не подключена — списания нет.",
        reply_markup=kb.as_markup()
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("buy:"))
async def buy(callback: CallbackQuery):
    code = callback.data.split(":", 1)[1]
    plan = PLANS.get(code)
    if not plan:
        await callback.answer("Тариф не найден.", show_alert=True)
        return
    await callback.message.answer(
        f"Вы выбрали {plan.title} за {plan.price_rub} ₽. "
        "Покупка пока недоступна: платёжный провайдер не подключён. "
        "Подписка не активирована, деньги не списаны."
    )
    await callback.answer()

@dp.callback_query(F.data == "my_sub")
async def my_sub(callback: CallbackQuery):
    row = latest_subscription(settings.database_path, callback.from_user.id)
    if row:
        text = f"Тариф: {row['plan_code']}\\nСтатус: {row['status']}\\nОкончание: {row['expires_at'] or 'не задано'}"
    else:
        text = "У вас пока нет оформленной подписки."
    await callback.message.answer(text)
    await callback.answer()

@dp.callback_query(F.data == "extra")
async def extra(callback: CallbackQuery):
    await callback.message.answer(
        f"Дополнительный пользователь: {EXTRA_MEMBER_PRICE_RUB} ₽/месяц. "
        "Добавление включим после подключения оплаты и серверной системы профилей."
    )
    await callback.answer()

@dp.callback_query(F.data == "clients")
async def clients(callback: CallbackQuery):
    await callback.message.answer(
        "Планируемые приложения: " + " и ".join(SUPPORTED_CLIENTS) +
        ". Совместимость ссылок проверим на реальных версиях приложений до запуска."
    )
    await callback.answer()

@dp.callback_query(F.data == "support")
async def support(callback: CallbackQuery):
    await callback.message.answer(
        "Поддержка SHADOW VPN настраивается. Контакт поддержки будет добавлен перед запуском."
    )
    await callback.answer()

async def main():
    init_db(settings.database_path)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
