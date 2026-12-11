from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup


reply_buttons = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Корзина"), KeyboardButton(text="Контакты")],
    [KeyboardButton(text="Каталог")]
], resize_keyboard=True, input_field_placeholder="Выбери кнопку")



inline_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")],
    [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")]
])


#homework4
# reply_buttons = ReplyKeyboardMarkup(keyboard=[
#     [KeyboardButton(text="Корзина"), KeyboardButton(text="Контакты")],
#     [KeyboardButton(text="Каталог")]
# ], resize_keyboard=True, input_field_placeholder="Выбери кнопку")



# inline_buttons = InlineKeyboardMarkup(inline_keyboard=[
#     [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")],
#     [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")]
# ])


# restart_buttons = InlineKeyboardMarkup(inline_keyboard=[
#     [InlineKeyboardButton(text="Сыграть еще раз", callback_data="start_quiz")]
# ])


# homework3
# reply_buttons = ReplyKeyboardMarkup(keyboard=[
#     [KeyboardButton(text="Python"), KeyboardButton(text="Java")],
#     [KeyboardButton(text="JavaScript")]
# ], resize_keyboard=True, input_field_placeholder="Выберите язык")

# inline_buttons = InlineKeyboardMarkup(inline_keyboard=[
#     [InlineKeyboardButton(text="Документация Python", url="https://docs.python.org/ru/3/")],
#     [InlineKeyboardButton(text="Документация Java", url="https://developer.mozilla.org/ru/docs/Web/JavaScript")],
#     [InlineKeyboardButton(text="Документация JavaScript", url="https://docs.oracle.com/en/java/")]
# ])