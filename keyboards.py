from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🏢 Studio"),
                KeyboardButton(text="🟣 Delvizz")
            ],
            [
                KeyboardButton(text="🛒 Товары"),
                KeyboardButton(text="💬 Поддержка")
            ],
            [
                KeyboardButton(text="❌ Скрыть меню")
            ]
        ],
        resize_keyboard=True
    )


def studio_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🧩 Моды")
            ],
            [
                KeyboardButton(text="📢 Реклама")
            ],
            [
                KeyboardButton(text="🛠 Услуги")
            ],
            [
                KeyboardButton(text="⬅️ Назад")
            ]
        ],
        resize_keyboard=True
    )


def delvizz_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🛒 Товары"),
                KeyboardButton(text="🛒 Покупная АДМ")
            ],
            [
                KeyboardButton(text="ℹ️ Информация")
            ],
            [
                KeyboardButton(text="⬅️ Назад")
            ]
        ],
        resize_keyboard=True
    )


def mods_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💎 Premium Plus — 700 RUB",
                    callback_data="premium_plus"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⭐ Premium — 650 RUB",
                    callback_data="premium"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔹 Lite — 450 RUB",
                    callback_data="lite"
                )
            ]
        ]
    )

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def payment_menu():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💳 Сбербанк",
                    callback_data="pay_sber"
                )
            ],
            [
                InlineKeyboardButton(
                    text="💰 ЮMoney",
                    callback_data="pay_yoomoney"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⭐ DonationAlerts",
                    callback_data="pay_donation"
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Отмена",
                    callback_data="cancel_buy"
                )
            ]
        ]
    )

def paid_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Я оплатил",
                    callback_data="paid"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data="back_payment"
                )
            ]
        ]
    )

def services_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📦 Залить мод - БД",
                    callback_data="upload_mod"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👨‍💻 Услуги разработчика",
                    callback_data="developer_service"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data="back"
                )
            ]
        ]
    )

def adm_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 1 lvl",
                    callback_data="adm_lvl_1"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 2 lvl",
                    callback_data="adm_lvl_2"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 3 lvl",
                    callback_data="adm_lvl_3"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 4 lvl",
                    callback_data="adm_lvl_4"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 5 lvl",
                    callback_data="adm_lvl_5"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🛡 Админка — 6 lvl",
                    callback_data="adm_lvl_6"
                )
            ],
        ]
    )

def products_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💰 Валюта"),
                KeyboardButton(text="🎁 Донат")
            ],
            [
                KeyboardButton(text="⬅️ Назад")
            ]
        ],
        resize_keyboard=True
    )

def currency_confirm_menu():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Подтвердить",
                    callback_data="confirm_currency"
                )
            ],
            [
                InlineKeyboardButton(
                    text="✏️ Изменить",
                    callback_data="change_currency"
                )
            ]
        ]
    )

def products_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💰 Валюта"),
                KeyboardButton(text="💎 Донат")
            ],
            [
                KeyboardButton(text="⬅️ Назад")
            ]
        ],
        resize_keyboard=True
    )

def donate_confirm_menu():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Подтвердить",
                    callback_data="confirm_donate"
                )
            ],
            [
                InlineKeyboardButton(
                    text="✏️ Изменить",
                    callback_data="change_donate"
                )
            ]
        ]
    )

def ads_price_menu():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="⏱ 1 час - 100 RUB",
                    callback_data="ads_100"
                )
            ],

            [
                InlineKeyboardButton(
                    text="⏱ 3 часа - 300 RUB",
                    callback_data="ads_300"
                )
            ],

            [
                InlineKeyboardButton(
                    text="📅 1 день - 400 RUB",
                    callback_data="ads_400"
                )
            ],

            [
                InlineKeyboardButton(
                    text="📅 7 дней - 600 RUB",
                    callback_data="ads_600"
                )
            ],

            [
                InlineKeyboardButton(
                    text="📌 Закреп +150 RUB",
                    callback_data="ads_150"
                )
            ]
        ]
    )

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def delvizz_info_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Назад",
                    callback_data="back_delvizz"
                )
            ]
        ]
    )