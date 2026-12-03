import re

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


if __name__ == "__main__":
    search_from_clipboard()
