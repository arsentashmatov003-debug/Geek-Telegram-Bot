from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def delete_confirm_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Да, удалить",
                    callback_data="confirm_delete"
                ),
                InlineKeyboardButton(
                    text="Отмена",
                    callback_data="cancel_delete"
                )
            ]
        ]
    )
