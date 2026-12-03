"""Вспомогательные функции для Problem Set 6."""
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent


def mailbox_lines() -> list[str]:
    with open(HERE / "mailbox.txt", encoding="utf-8") as source:
        return source.read().splitlines()


def sender_addresses() -> list[str]:
    """Адреса из заголовков "From: адрес" (не из служебных строк "From адрес дата")."""
    return [line.split()[1] for line in mailbox_lines() if line.startswith("From:")]


def frequency_table(counter: Counter, order=None) -> list[str]:
    """Строки вида "значение  N". По умолчанию сначала самые частые."""
    keys = sorted(counter, key=order) if order else [key for key, _ in counter.most_common()]
    width = max(map(len, map(str, keys)), default=0)
    return [f"{str(key):<{width}}  {counter[key]:>3}" for key in keys]


def write_output(task: int, header: str, body: list[str]) -> None:
    text = "\n".join([header, *body])
    print(text)
    (HERE / f"output{task}.txt").write_text(text + "\n", encoding="utf-8")
