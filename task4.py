"""PS6, задача 4: уникальные домены отправителей (по алфавиту)."""
from collections import Counter

from common import frequency_table, sender_addresses, write_output


def main() -> None:
    domains = Counter(address.rpartition("@")[2].lower() for address in sender_addresses())
    write_output(4, f"Уникальных доменов: {len(domains)}", frequency_table(domains, order=str))


if __name__ == "__main__":
    main()
