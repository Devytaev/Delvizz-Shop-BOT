from aiogram import Router
from aiogram.filters import CommandStart
from database import save_user, get_user_by_username

from aiogram.types import (
    Message,
    CallbackQuery,
    ReplyKeyboardRemove,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from aiogram.fsm.context import FSMContext

from datetime import datetime

from keyboards import donate_confirm_menu

from keyboards import ads_price_menu

from keyboards import currency_confirm_menu

from config import ADMIN_GROUP_ID

from states import BuyState


from keyboards import (
    main_menu,
    studio_menu,
    delvizz_menu,
    mods_menu,
    payment_menu,
    paid_menu,
    services_menu,
    adm_menu,
    products_menu
)


router = Router()


# -------- Старт --------

@router.message(CommandStart())
async def start(message: Message):

    save_user(
        message.from_user.username,
        message.from_user.id
    )

    await message.answer(
        "👋 <b>Добро пожаловать в Delvizz Shop!</b>\n\n"
        "Выберите нужный раздел:",
        reply_markup=main_menu()
    )


# -------- Studio --------

@router.message(lambda message: message.text == "🏢 Studio")
async def studio(message: Message):

    await message.answer(
        "🏢 <b>Раздел Studio</b>\n\n"
        "Выберите действие:",
        reply_markup=studio_menu()
    )


# -------- Delvizz --------

@router.message(lambda message: message.text == "🟣 Delvizz")
async def delvizz(message: Message):

    await message.answer(
        "🟣 <b>Раздел Delvizz</b>\n\n"
        "Выберите действие:",
        reply_markup=delvizz_menu()
    )


# -------- Назад --------

@router.message(lambda message: message.text == "⬅️ Назад")
async def back(message: Message):

    await message.answer(
        "🏠 Главное меню:",
        reply_markup=main_menu()
    )


# -------- Поддержка --------

@router.message(lambda message: message.text == "💬 Поддержка")
async def support(message: Message):

    await message.answer(
        "💬 Поддержка Delvizz Shop\n\n"
        "Свяжитесь с нами: @DELVIZZ_OFFICIAL"
    )


# -------- Скрыть меню --------

@router.message(lambda message: message.text == "❌ Скрыть меню")
async def hide_menu(message: Message):

    await message.answer(
        "✅ Меню скрыто.\n\n"
        "Используйте /start чтобы открыть снова.",
        reply_markup=ReplyKeyboardRemove()
    )


# -------- Моды --------

@router.message(lambda message: message.text == "🧩 Моды")
async def studio_mods(message: Message):

    await message.answer(
        "🧩 <b>Добро пожаловать в магазин модов Delvizz Shop!</b>\n\n"

        "💎 <b>Premium Plus — 700 RUB</b>\n"
        "• Все обновления первыми\n"
        "• Полный доступ к моду\n\n"

        "⭐ <b>Premium — 650 RUB</b>\n"
        "• Доступ к приватному моду\n\n"

        "🔹 <b>Lite — 450 RUB</b>\n"
        "• Текущая версия мода\n\n"

        "👇 Выберите тариф:",
        reply_markup=mods_menu()
    )


# -------- Premium Plus --------

@router.callback_query(lambda c: c.data == "premium_plus")
async def premium_plus(callback: CallbackQuery, state: FSMContext):

    await state.update_data(
    product="Premium Plus",
    section="Моды",
    price=700
)

    await callback.answer()

    await callback.message.answer(
        "💎 <b>Premium Plus</b>\n\n"
        "Цена: <b>700 RUB</b>\n\n"
        "Выберите способ оплаты:",
        reply_markup=payment_menu()
    )


# -------- Premium --------

@router.callback_query(lambda c: c.data == "premium")
async def premium(callback: CallbackQuery, state: FSMContext):

    await state.update_data(
    product="Premium",
    section="Моды",
    price=450
)
    await callback.answer()

    await callback.message.answer(
        "⭐ <b>Premium</b>\n\n"
        "Цена: <b>650 RUB</b>\n\n"
        "Выберите способ оплаты:",
        reply_markup=payment_menu()
    )


# -------- Lite --------

@router.callback_query(lambda c: c.data == "lite")
async def lite(callback: CallbackQuery, state: FSMContext):

    await state.update_data(
        product="Lite",
        section="Моды",
        price=450
    )

    await callback.answer()

    await callback.message.answer(
        "🔹 <b>Lite</b>\n\n"
        "Цена: <b>450 RUB</b>\n\n"
        "Выберите способ оплаты:",
        reply_markup=payment_menu()
    )

    # -------- Оплата Сбербанк --------

@router.callback_query(lambda c: c.data == "pay_sber")
async def pay_sber(callback: CallbackQuery, state: FSMContext):

    data = await state.get_data()

    product = data.get("product", "Не выбран")
    price = data.get("price", 0)

    await callback.answer()

    await callback.message.answer(
        f"💳 <b>Оплата через Сбербанк</b>\n\n"

        f"📦 Товар: <b>{product}</b>\n"
        f"💰 Сумма: <b>{price} RUB</b>\n\n"

        "━━━━━━━━━━━━━━━\n"
        "🏦 <b>Реквизиты:</b>\n\n"

        "💳 Карта:\n"
        "<code>2202208374922970</code>\n\n"

        "⚠️ После оплаты нажмите кнопку ниже и отправьте скриншот.",
        reply_markup=paid_menu()
    )


# -------- Оплата ЮMoney --------

@router.callback_query(lambda c: c.data == "pay_yoomoney")
async def pay_yoomoney(callback: CallbackQuery, state: FSMContext):

    data = await state.get_data()

    product = data.get("product", "Не выбран")
    price = data.get("price", 0)

    wallet = "4100118568107243"


    payment_link = (
        "https://yoomoney.ru/quickpay/confirm"
        f"?receiver={wallet}"
        "&quickpay-form=shop"
        f"&targets={product}"
        f"&sum={price}"
    )


    await callback.answer()


    await callback.message.answer(
        f"💰 <b>Оплата через ЮMoney</b>\n\n"

        f"📦 Товар: <b>{product}</b>\n"
        f"💵 Сумма: <b>{price} RUB</b>\n\n"

        "Нажмите кнопку ниже для оплаты 👇",

        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="💳 Оплатить ЮMoney",
                        url=payment_link
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="✅ Я оплатил",
                        callback_data="paid"
                    )
                ]
            ]
        )
    )



# -------- Пользователь нажал оплатил --------

@router.callback_query(lambda c: c.data == "paid")
async def paid(callback: CallbackQuery, state: FSMContext):

    await callback.answer()


    await state.set_state(
        BuyState.waiting_payment_screen
    )


    await callback.message.answer(
        "📎 <b>Отправьте скриншот оплаты сюда.</b>\n\n"
        "После проверки администрация подтвердит покупку."
    )



# -------- Назад к оплате --------

@router.callback_query(lambda c: c.data == "back_payment")
async def back_payment(callback: CallbackQuery):

    await callback.answer()


    await callback.message.answer(
        "👇 Выберите способ оплаты:",
        reply_markup=payment_menu()
    )



# -------- Отмена покупки --------

@router.callback_query(lambda c: c.data == "cancel_buy")
async def cancel_buy(callback: CallbackQuery):

    await callback.answer()


    await callback.message.answer(
        "❌ Покупка отменена."
    )



# -------- Получение скриншота --------

@router.message(BuyState.waiting_payment_screen)
async def get_payment_screen(
        message: Message,
        state: FSMContext
):

    if not message.photo:
        await message.answer(
            "❌ Отправьте именно фото скриншота оплаты."
        )
        return


    data = await state.get_data()

    product = data.get(
        "product",
        "Не выбран"
    )

    price = data.get(
        "price",
        0
    )


    username = (
        f"@{message.from_user.username}"
        if message.from_user.username
        else "Нет username"
    )


    name = message.from_user.full_name


    date = datetime.now().strftime(
        "%d.%m.%Y %H:%M"
    )

    amount = data.get(
        "amount",
        0
    )

    nick = data.get(
        "nick",
        "Нет"
    )


    admin_text = (

    "🛒 <b>Новая заявка Delvizz Shop</b>\n\n"

    f"📂 Раздел: <b>{data.get('section','Не указан')}</b>\n"

    f"📦 Товар: <b>{product}</b>\n"

    f"💰 Сумма: <b>{price} RUB</b>\n\n"

    f"🎮 Игровой ник: <b>{nick}</b>\n"

    f"💎 Количество валюты: <b>{amount:,}</b>\n\n"

    "👤 <b>Покупатель:</b>\n"

    f"Имя: {name}\n"
    f"Username: {username}\n"
    f"ID: <code>{message.from_user.id}</code>\n\n"

    f"📅 Дата заказа: {date}\n\n"

    "📎 Скриншот оплаты ниже 👇"
)


    text_message = await message.bot.send_message(
        chat_id=ADMIN_GROUP_ID,
        text=admin_text
    )


    save_user(
    message.from_user.username or "None",
    message.from_user.id
)


    await message.bot.send_photo(
        chat_id=ADMIN_GROUP_ID,
        photo=message.photo[-1].file_id,
        caption="💳 Скриншот оплаты"
    )


    await message.answer(
        "✅ Скриншот отправлен администрации.\n\n"
        "Ожидайте проверки оплаты."
    )


    await state.clear()

# -------- Ответ администратора --------

@router.message(
    lambda message: message.chat.id == ADMIN_GROUP_ID
)
async def admin_reply(message: Message):

    if not message.text:
        return

    if not message.text.startswith("@"):
        return


    parts = message.text.split(maxsplit=1)

    username = parts[0][1:]  # убираем @


    user_id = get_user_by_username(username)


    print("Ищем пользователя:", username)
    print("Наш ID:", user_id)


    if not user_id:
        await message.reply(
            "❌ Пользователь не найден."
        )
        return


    if len(parts) > 1:
        text = parts[1]
    else:
        text = "Сообщение от администрации."


    await message.bot.send_message(
        chat_id=user_id,
        text=(
            "💬 <b>Сообщение от администрации "
            "Delvizz Shop:</b>\n\n"
            f"{text}"
        )
    )


    await message.reply(
        "✅ Сообщение отправлено."
    )

    # -------- Реклама --------

# -------- Реклама --------

@router.message(lambda message: message.text == "📢 Реклама")
async def studio_ads(message: Message, state: FSMContext):

    await message.answer(
        "📢 <b>Реклама Delvizz Studio</b>\n\n"

        "Вы можете заказать рекламу вашего проекта.\n\n"

        "💰 <b>Прайс:</b>\n\n"

        "⏱ 1 час — <b>100 RUB</b>\n"
        "⏱ 3 часа — <b>300 RUB</b>\n"
        "📅 1 день — <b>400 RUB</b>\n"
        "📅 7 дней — <b>600 RUB</b>\n"
        "📌 С закрепом — <b>+150 RUB</b>\n\n"

        "📌 Для заявки отправьте:\n"
        "• Название проекта\n"
        "• Описание рекламы\n"
        "• Ссылку\n"
        "• Желаемый срок рекламы\n\n"

        "👇 Отправьте вашу заявку сообщением."
    )


    await state.set_state(
        BuyState.waiting_ads_text
    )



# -------- Услуги --------

@router.message(lambda message: message.text == "🛠 Услуги")
async def studio_services(message: Message):

    await message.answer(
"🛠 <b>Добро пожаловать в Delvizz Shop!</b>\n\n"

"📦 <b>Залить мод - БД</b>\n\n"

"В услугу входит:\n\n"

"• Залить мод\n"
"• Залить БД\n"
"• Поменять название проекта\n"
"• Поменять ссылки\n\n"

"💰 Стоимость: <b>120 RUB</b>\n\n"


"👨‍💻 <b>Услуги разработчика</b>\n\n"

"Создание и настройка игровых проектов.\n"
"Помощь с кодом, модами и сервером.\n\n"

"💰 Стоимость: <b>1500 RUB</b>\n\n"

"👇 Выберите услугу:",

reply_markup=services_menu()
)

# -------- Залить мод и БД --------

@router.callback_query(lambda c: c.data == "upload_mod")
async def upload_mod(callback: CallbackQuery, state: FSMContext):

    await state.update_data(
    product="Залить мод - БД",
    section="Услуги",
    price=120
)

    await callback.answer()

    await callback.message.answer(
        "📦 <b>Залить мод - БД</b>\n\n"

        "В услугу входит:\n\n"

        "• Залить мод\n"
        "• Залить БД\n"
        "• Поменять название проекта\n"
        "• Поменять ссылки\n\n"

        "💰 <b>Стоимость: 120 RUB</b>\n\n"

        "Выберите способ оплаты:",
        reply_markup=payment_menu()
    )

    # -------- Покупная АДМ --------

@router.message(lambda message: message.text == "🛒 Покупная АДМ")
async def buy_adm(message: Message):

    await message.answer(
        "🛒 <b>Добро пожаловать в Delvizz Shop!</b>\n\n"

        "Вы попали в раздел 🛡 <b>Покупная АДМ</b>.\n\n"

        "Здесь вы можете приобрести "
        "покупную администрацию для вашей игры.\n\n"

        "🔥 Доступны уровни администратора "
        "от <b>1 до 6 уровня</b>.\n\n"

        "⚡ Каждый уровень имеет свои "
        "возможности и привилегии.\n\n"

        "💎 Выберите подходящий уровень "
        "администрации:",
        
        reply_markup=adm_menu()
    )

    # -------- Товары --------

@router.message(lambda message: message.text == "🛒 Товары")
async def products(message: Message):

    await message.answer(
        "🛒 <b>Товары Delvizz Shop</b>\n\n"
        "Выберите нужный раздел:",
        reply_markup=products_menu()
    )


# -------- Валюта --------

@router.message(lambda message: message.text == "💰 Валюта")
async def currency(message: Message, state: FSMContext):

    await message.answer(
        "💰 <b>Добро пожаловать в Delvizz Shop!</b>\n\n"

        "Вы попали в раздел 💎 <b>Валюта</b>.\n\n"

        "Здесь вы можете приобрести игровую валюту "
        "на нашем сервера.\n\n"

        "💵 <b>Стоимость:</b>\n"
        "1 000 000 валюты = 2 RUB\n\n"

        "⚡ После подтверждения оплаты "
        "валюта будет выдана на ваш игровой аккаунт.\n\n"

        "Для оформления заказа отправьте:\n\n"

        "🎮 Игровой ник\n"
        "💰 Количество валюты\n\n"

        "Пример:\n"
        "Nick_Player\n"
        "100000000\n\n"

        "👇 Сначала напишите ваш игровой ник:"
    )

    await state.set_state(
        BuyState.waiting_currency_nick
    )


# -------- Получаем ник --------

@router.message(BuyState.waiting_currency_nick)
async def currency_nick(message: Message, state: FSMContext):

    await state.update_data(
        nick=message.text
    )

    await message.answer(
        "Теперь напишите сколько валюты хотите купить:\n\n"
        "Пример: 100000000"
    )

    await state.set_state(
        BuyState.waiting_currency_amount
    )


# -------- Получаем количество --------

@router.message(BuyState.waiting_currency_amount)
async def currency_amount(message: Message, state: FSMContext):

    try:
        amount = int(
            message.text.replace(" ", "")
        )

    except:

        await message.answer(
            "❌ Введите только число.\n\n"
            "Пример:\n"
            "50000000"
        )

        return


    data = await state.get_data()

    nick = data["nick"]


    price = amount / 1000000 * 2


    await state.update_data(
        amount=amount,
        price=price
    )


    await message.answer(
        "🛒 <b>Ваш заказ:</b>\n\n"

        f"🎮 Игрок: <b>{nick}</b>\n"
        f"💰 Валюта: <b>{amount:,}</b>\n"
        f"💵 Цена: <b>{price} RUB</b>\n\n"

        "Проверьте данные.\n"
        "Если всё верно нажмите подтвердить.",
        
        reply_markup=donate_confirm_menu()
    )

# -------- Подтвердить валюту --------

@router.callback_query(lambda c: c.data == "confirm_currency")
async def confirm_currency(
        callback: CallbackQuery,
        state: FSMContext
):

    data = await state.get_data()

    await state.update_data(
        product="Игровая валюта",
        section="Валюта",
        price=data["price"],
        amount=data["amount"],
        nick=data["nick"]
    )

    await callback.answer()

    await callback.message.answer(
        "✅ <b>Заказ подтверждён!</b>\n\n"

        f"🎮 Ник: <b>{data['nick']}</b>\n"
        f"💰 Валюта: <b>{data['amount']:,}</b>\n"
        f"💵 Сумма: <b>{data['price']} RUB</b>\n\n"

        "Теперь выберите способ оплаты:",
        reply_markup=payment_menu()
    )



# -------- Изменить количество --------

@router.callback_query(lambda c: c.data == "change_currency")
async def change_currency(
        callback: CallbackQuery,
        state: FSMContext
):

    await callback.answer()


    await callback.message.answer(
        "✏️ Напишите новое количество валюты:"
    )


    await state.set_state(
        BuyState.waiting_currency_amount
    )

# -------- Донат --------

@router.message(lambda message: message.text == "💎 Донат")
async def donate(message: Message, state: FSMContext):

    await message.answer(
        "💎 <b>Добро пожаловать в Delvizz Shop!</b>\n\n"

        "Вы попали в раздел 💎 <b>Донат</b>.\n\n"

        "Здесь вы можете приобрести донат "
        "на нашем сервере.\n\n"

        "💵 <b>Стоимость:</b>\n"
        "1000 доната = 150 RUB\n\n"

        "⚡ После оплаты донат будет выдан "
        "на ваш аккаунт.\n\n"

        "Для заказа отправьте:\n\n"

        "🎮 Игровой ник\n"
        "💎 Количество доната\n\n"

        "Пример:\n"
        "Nick_Player\n"
        "5000\n\n"

        "👇 Напишите ваш игровой ник:"
    )


    await state.set_state(
        BuyState.waiting_donate_nick
    )


# -------- Получаем ник доната --------

@router.message(BuyState.waiting_donate_nick)
async def donate_nick(
        message: Message,
        state: FSMContext
):

    await state.update_data(
        nick=message.text
    )


    await message.answer(
        "Теперь напишите сколько доната хотите купить:\n\n"
        "Пример: 5000"
    )


    await state.set_state(
        BuyState.waiting_donate_amount
    )


# -------- Получаем количество доната --------

@router.message(BuyState.waiting_donate_amount)
async def donate_amount(
        message: Message,
        state: FSMContext
):

    try:

        amount = int(
            message.text.replace(" ", "")
        )

    except:

        await message.answer(
            "❌ Введите только число.\n\n"
            "Пример: 5000"
        )

        return


    if amount < 1000:

        await message.answer(
            "❌ Минимальная покупка — 1000 доната."
        )

        return


    data = await state.get_data()


    nick = data["nick"]


    price = amount / 1000 * 150


    await state.update_data(
        amount=amount,
        price=price,
        product="Игровой донат",
        section="Донат"
    )


    await message.answer(
        "🛒 <b>Ваш заказ:</b>\n\n"

        f"🎮 Игрок: <b>{nick}</b>\n"
        f"💎 Донат: <b>{amount:,}</b>\n"
        f"💵 Цена: <b>{price} RUB</b>\n\n"

        "Проверьте данные.\n"
        "Если всё верно нажмите подтвердить.",

        reply_markup=donate_confirm_menu()
    )

    # -------- Подтвердить донат --------

@router.callback_query(lambda c: c.data == "confirm_donate")
async def confirm_donate(
        callback: CallbackQuery,
        state: FSMContext
):

    data = await state.get_data()

    await state.update_data(
        product="Игровой донат",
        section="Донат",
        price=data["price"],
        amount=data["amount"],
        nick=data["nick"]
    )

    await callback.answer()

    await callback.message.answer(
        "✅ <b>Заказ доната подтверждён!</b>\n\n"

        f"🎮 Ник: <b>{data['nick']}</b>\n"
        f"💎 Донат: <b>{data['amount']:,}</b>\n"
        f"💵 Сумма: <b>{data['price']} RUB</b>\n\n"

        "Теперь выберите способ оплаты:",
        reply_markup=payment_menu()
    )


# -------- Изменить количество доната --------

@router.callback_query(lambda c: c.data == "change_donate")
async def change_donate(
        callback: CallbackQuery,
        state: FSMContext
):

    await callback.answer()

    await callback.message.answer(
        "✏️ Напишите новое количество доната:"
    )

    await state.set_state(
        BuyState.waiting_donate_amount
    )

    # -------- Получение рекламы --------

@router.message(BuyState.waiting_ads_text)
async def get_ads_text(
        message: Message,
        state: FSMContext
):

    await state.update_data(
        product="Реклама Delvizz Studio",
        section="Реклама",
        ads_text=message.text
    )


    await message.answer(
        "✅ <b>Заявка получена!</b>\n\n"

        f"📢 Ваша реклама:\n"
        f"<i>{message.text}</i>\n\n"

        "Теперь выберите стоимость рекламы 👇"
    )


    await message.answer(
        "💰 <b>Прайс рекламы:</b>\n\n"

        "⏱ 1 час — 100 RUB\n"
        "⏱ 3 часа — 300 RUB\n"
        "📅 1 день — 400 RUB\n"
        "📅 7 дней — 600 RUB\n"
        "📌 С закрепом — +150 RUB",

        reply_markup=ads_price_menu()
    )


# -------- Выбор цены рекламы --------

@router.callback_query(
    lambda c: c.data.startswith("ads_")
)
async def ads_price(
        callback: CallbackQuery,
        state: FSMContext
):

    price = int(
        callback.data.replace("ads_", "")
    )


    await state.update_data(
        price=price
    )


    await callback.answer()


    data = await state.get_data()


    await callback.message.answer(
        "📢 <b>Реклама Delvizz Studio</b>\n\n"

        f"💰 Цена: <b>{price} RUB</b>\n\n"

        "Выберите способ оплаты:",

        reply_markup=payment_menu()
    )

    # -------- Оплата DonationAlerts --------

@router.callback_query(lambda c: c.data == "pay_donation")
async def pay_donation(
        callback: CallbackQuery,
        state: FSMContext
):

    data = await state.get_data()

    product = data.get(
        "product",
        "Не выбран"
    )

    price = data.get(
        "price",
        0
    )


    await callback.answer()


    await callback.message.answer(
        f"⭐ <b>Оплата через DonationAlerts</b>\n\n"

        f"📦 Товар: <b>{product}</b>\n"
        f"💰 Сумма: <b>{price} RUB</b>\n\n"

        "Нажмите кнопку ниже для оплаты 👇",

        reply_markup=InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="⭐ Оплатить DonationAlerts",
                        url="https://www.donationalerts.com/r/DELVIZZ_OFFICIAL1"
                    )
                ],
                [
                    InlineKeyboardButton(
                        text="✅ Я оплатил",
                        callback_data="paid"
                    )
                ]
            ]
        )
    )

    # -------- Услуги разработчика --------

@router.callback_query(lambda c: c.data == "developer_service")
async def developer_service(
        callback: CallbackQuery,
        state: FSMContext
):

    await state.update_data(
        product="Услуги разработчика",
        section="Услуги",
        price=1500
    )

    await callback.answer()

    await callback.message.answer(
        "👨‍💻 <b>Услуги разработчика</b>\n\n"

        "💰 Стоимость: <b>1500 RUB</b>\n\n"

        "После оплаты ожидайте связи с разработчиком.\n"
        "Мы свяжемся с вами для уточнения деталей.\n\n"

        "👇 Подтвердите заказ и выберите способ оплаты:",
        
        reply_markup=donate_confirm_menu()
    )

# -------- Info Delvizz --------

@router.message(lambda message: message.text == "ℹ️ Информация")
async def delvizz_info(message: Message):

    text = (
        "😘 <b>РЕСУРСЫ ПРОЕКТА</b> 😘\n\n"

        "📱 <b>Беседа игроков TG:</b>\n"
        "https://t.me/+cTvyyN5guFRiMTYx\n\n"

        "💬 <b>Discord:</b>\n"
        "https://discord.gg/C9zSFUvRdM\n\n"

        "✅ <b>VK:</b>\n"
        "https://vk.ru/delvizzonline\n\n"

        "💬 <b>Форум:</b>\n"
        "https://forum.delvizz-rp.ru/index.php"
    )

    await message.answer(
        text,
        reply_markup=delvizz_menu()
    )


# Получение ID фотографии
@router.message()
async def get_photo_id(message: Message):

    if message.photo:
        print("ID фото:", message.photo[-1].file_id)