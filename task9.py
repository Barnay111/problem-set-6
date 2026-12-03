"""PS6, задача 9: уникальные IP-адреса из заголовков "Received:".

Кандидаты ищем простым шаблоном, а проверяет их модуль ipaddress:
он отбрасывает невозможные адреса и правильно сортирует их по числу,
а не по тексту (10.0.0.2 идёт раньше 10.0.0.10).
"""
import ipaddress
import re
from collections import Counter

from common import mailbox_lines, write_output

CANDIDATE = re.compile(r"\d+(?:\.\d+){3}")


def received_ips(lines: list[str]) -> Counter:
    found = Counter()
    for line in lines:
        if not line.startswith("Received:"):
            continue
        for text in CANDIDATE.findall(line):
            try:
                found[ipaddress.IPv4Address(text)] += 1
            except ipaddress.AddressValueError:
                pass
    return found


def main() -> None:
    ips = received_ips(mailbox_lines())
    body = [f"{str(ip):<16} {ips[ip]:>3}" for ip in sorted(ips)]
    write_output(9, f"Уникальных IP-адресов: {len(ips)}", body)


if __name__ == "__main__":
    main()
