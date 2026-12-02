import re

with open("mailbox.txt", "r", encoding="utf-8") as file:
    content = file.read()

accounts = sorted(set(re.findall(r"^From:\s*([a-zA-Z0-9._-]+)@", content, re.MULTILINE)))

result_lines = [f"Уникальных аккаунтов отправителей: {len(accounts)}"] + accounts
output_text = "\n".join(result_lines)

print(output_text)
with open("output.txt", "w", encoding="utf-8") as out:
    out.write(output_text + "\n")