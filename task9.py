import re

with open("mailbox.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

unique_ips = set()
for line in lines:
    if line.startswith("Received:"):
        found = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)
        unique_ips.update(found)

sorted_ips = sorted(unique_ips)
result_lines = [f"Уникальных IP-адресов: {len(sorted_ips)}"] + sorted_ips
output_text = "\n".join(result_lines)

print(output_text)
with open("output.txt", "w", encoding="utf-8") as out:
    out.write(output_text + "\n")