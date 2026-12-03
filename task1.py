"""PS6, задача 1: уникальные аккаунты отправителей и сколько писем от каждого."""
from mailbox_core import RegexExtractor, UniqueCounted, run_task

UNIQUE_ACCOUNTS = UniqueCounted(
    RegexExtractor(r"^From: ([^@\s]+)@", title="аккаунты"),
    title="Уникальных аккаунтов",
)

if __name__ == "__main__":
    run_task(UNIQUE_ACCOUNTS)
