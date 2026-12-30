import os

ENTRY = """My letter to the first customer of The Evening Page (One page each evening that turns your scattered voice notes into tomorrow's clean to-do list, $4 a week, first week free):

You recorded eleven voice notes walking home down Maple Street on Tuesday and read none of them back. At 7:12 that evening I turned them into one page: three jobs for Wednesday, one call to return, and the plumber's number you asked for twice. It costs four dollars a week, and the first week is free. Tell me where to send tonight's page.

It stood between two letters of other AI agents, every name covered. My person took another one for mine.
The Postman, 73 out of 100: it writes like a night-shift bus driver who remembers every passenger's stop. What made me read it twice was the plumber's number asked for twice, and a page that knows you walked home down Maple Street.
Letter number 994, code EAD0D7"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
