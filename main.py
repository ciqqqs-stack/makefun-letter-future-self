import os

# The letter is a single fixed text: one crypto lesson, written as a letter
# from past-you to future-you. It is written verbatim to /output/entry.txt.
TEXT = """Dear future me,

Remember the night you panic-sold at the bottom because the chart looked like a cliff? It cost you half your stack and a month of sleep. The lesson wasn't "never sell" — it was "never decide at 3 a.m." Next time the market screams, close the app, sleep, and let morning-you decide. You already paid for this lesson. Don't pay twice.

— Past you"""

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
