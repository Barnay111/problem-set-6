"""PS6, задача 3: сколько писем и сколько строк в каждом письме.

Находим номера строк, где начинаются письма; размер письма —
разница между началом следующего письма и началом текущего.
"""
from common import mailbox_lines, write_output


def message_sizes(lines: list[str]) -> list[int]:
    starts = [index for index, line in enumerate(lines) if line.startswith("From ")]
    bounds = starts + [len(lines)]
    return [end - begin for begin, end in zip(bounds, bounds[1:])]


def main() -> None:
    sizes = message_sizes(mailbox_lines())
    body = [f"#{number:<3} {size} строк" for number, size in enumerate(sizes, start=1)]
    if sizes:
        body.append(
            f"самое короткое: {min(sizes)}, самое длинное: {max(sizes)}, "
            f"в среднем: {sum(sizes) / len(sizes):.1f} строк"
        )
    write_output(3, f"Всего писем: {len(sizes)}", body)


if __name__ == "__main__":
    main()
