def get_mask_card_number(card_number: str) -> str:
    """Функиця принимает на вход номер карты и возращает её маску"""
    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"


print(get_mask_card_number("7000792289606361"))


def get_mask_account(mask_number: str) -> str:
    """Функиця принимает на вход номер счёта и возращает маску"""
    return f"**{mask_number[-4:]}"


print(get_mask_account("7365410 8430135874305"))
