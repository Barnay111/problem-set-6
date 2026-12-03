"""PS6, задача 1: уникальные аккаунты отправителей.

Для каждого аккаунта показываем, сколько писем он отправил.
"""
from collections import Counter

from common import frequency_table, sender_addresses, write_output


def main() -> None:
    accounts = Counter(address.partition("@")[0] for address in sender_addresses())
    write_output(1, f"Уникальных аккаунтов: {len(accounts)}", frequency_table(accounts))


if __name__ == "__main__":
    main()
