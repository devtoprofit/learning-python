import re
from calendar import isleap

import pyperclip


def search_phone(text: str) -> list[str]:
    """Search phone numbers in text"""

    matches: list[str] = []
    phone_regex = re.compile(r"""(
        (\d{3}|\(\d{3}\))?              # Код региона
        ([\s\-.])?                      # разделитель
        (\d{3})                         # первые 3 цифры
        ([\s\-.])                       # разделитель
        (\d{4})                         # последние 4 цифры
        (\s*(ext|x|ext.)\s*(\d{2, 5}))? # добавочный номер
    )""", re.VERBOSE)

    for groups in phone_regex.findall(text):
        phone_groups: list[str] = []
        if groups[1]:
            phone_groups.append(groups[1])
        phone_groups.append(groups[3])
        phone_groups.append(groups[5])

        phone_num = "-".join(phone_groups)
        if groups[8] != "":
            phone_num += " x" + groups[8]
        matches.append(phone_num)

    return matches


def search_email(text: str) -> list[str]:
    """Search emails in text"""

    matches: list[str] = []
    email_regex = re.compile(r"""(
        [a-zA-Z0-9._%+-]+   # имя пользователя
        @                   # символ @
        [a-zA-Z0-9.-]+      # домен
        (\.[a-zA-Z]{2,4})   # остальная часть адреса
        )""", re.VERBOSE)

    for groups in email_regex.findall(text):
        matches.append(groups[0])

    return matches


def search_date(text: str) -> list[str]:
    """Search date in text"""

    regex = re.compile(r"""
        ([0-3]?[0-9])               # day
        /                           # separator
        (0?[1-9]|1[0-2])            # month
        /                           # separator
        ([1-2][0-9]{3})             # year
        """, re.VERBOSE)

    matches = regex.findall(text)
    result: list[str] = []

    for found_date in matches:
        day, month, year = map(int, found_date)

        match month:
            case 2:         # 28 or 29 days in a month
                max_day = 29 if isleap(year) else 28
            case 4|6|9|11:  # 30 days in a month
                max_day = 30
            case _:         # 31 days in a month
                max_day = 31

        if day > max_day:
            continue

        result_date = f"{day:02d}/{month:02d}/{year}"
        result.append(result_date)

    return result


def search_from_clipboard() -> None:
    """Search phone numbers and emails in clipboard text"""

    text = str(pyperclip.paste())
    matches: list[str] = []
    matches.extend(search_phone(text))
    matches.extend(search_email(text))

    if len(matches) > 0:
        pyperclip.copy("\n".join(matches))
        print("Copied to the clipboard:")
        print("\n".join(matches))
    else:
        print("No phone numbers or email addresses were found.")


def is_strong_password(password: str) -> bool:
    """Check if password is strong password"""

    uppercase = re.search(r"(?>.*?)[A-Z]", password)
    lowercase = re.search(r"(?>.*?)[a-z]", password)
    numbers = re.search(r"(?>.*?)[0-9]", password)
    min_length = re.search(r"[a-zA-Z0-9]{8}", password)

    password_is_strong = all([
        uppercase,
        lowercase,
        numbers,
        min_length,
    ])

    return password_is_strong


def restrip(text: str, chars: str | None = None) -> str:
    pattern = r"\s" if chars is None else chars
    new_text = re.sub(f"^{pattern}*", "", text)
    new_text = re.sub(f"{pattern}*$", "", new_text)

    return new_text

if __name__ == "__main__":
    search_from_clipboard()
