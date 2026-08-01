from aiogram.fsm.state import State, StatesGroup


class BuyState(StatesGroup):

    # Оплата
    waiting_payment_screen = State()

    # Реклама
    waiting_ads_text = State()

    # Валюта
    waiting_currency_nick = State()
    waiting_currency_amount = State()

    # Донат
    waiting_donate_nick = State()
    waiting_donate_amount = State()