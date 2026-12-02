with open("mailbox.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

emails_line_counts = []
current_count = 0

for line in lines:
    if line.startswith("From "):
        if current_count > 0:
            emails_line_counts.append(current_count)
        current_count = 1
    elif current_count > 0:
        current_count += 1

if current_count > 0:
    emails_line_counts.append(current_count)

result_lines = [f"Всего писем: {len(emails_line_counts)}"]
for idx, count in enumerate(emails_line_counts, start=1):
    result_lines.append(f"Письмо #{idx}: {count} строк")

output_text = "\n".join(result_lines)
print(output_text)
with open("output.txt", "w", encoding="utf-8") as out:
    out.write(output_text + "\n")