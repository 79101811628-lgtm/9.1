from masks import get_mask_card_number
from masks import get_mask_account


def mask_account_card(account_info: str) -> str:
    """Функция которая принимает и карту и номер счёта, выдавая маску"""

    parts = account_info.lower().split()

    number_part = parts[-1]

    if parts[0] == "счет":
        acount_number = "".join(parts[1:])
        masks_score = get_mask_account(acount_number)
        return f"счет {masks_score}"
    else:
        card_number = number_part
        card_name = "".join(parts[:-1])
        masks_card = get_mask_card_number(card_number)
        return f"{card_name} {masks_card}"


test1 = "Maestro 1596837868705199"
test2 = "Счет 64686473678894779589"
test3 = "MasterCard 7158300734726758"
test4 = "Счет 35383033474447895560"
test5 = "Visa Classic 6831982476737658"
test6 = "Visa Platinum 8990922113665229"
test7 = "Visa Gold 5999414228426353"
test8 = "Счет 73654108430135874305"
print(mask_account_card(test1))
print(mask_account_card(test2))
print(mask_account_card(test3))
print(mask_account_card(test4))
print(mask_account_card(test5))
print(mask_account_card(test6))
print(mask_account_card(test7))
print(mask_account_card(test8))


def get_date(date_str: str) -> str:
    date = date_str.split("T")[0]
    year, month, day = date.split("-")
    return f"{day}.{month}.{year}"


print(get_date("2024-03-11T02:26:18.671407"))
