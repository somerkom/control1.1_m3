import os
from datetime import datetime

FILE_NAME = "history.txt"


def read_history():
    data = []
    if os.path.isfile(FILE_NAME):
        f = open(FILE_NAME, "r", encoding="utf-8")
        for line in f:
            data.append(line.strip())
        f.close()
    return data[-5:]


def write_history(data):
    f = open(FILE_NAME, "w", encoding="utf-8")
    for line in data:
        f.write(line + "\n")
    f.close()


history = read_history()

while True:
    print("\n--- ПОСЛЕДНИЕ ПРИВЕТСТВИЯ ---")
    if len(history) == 0:
        print("[история пустая]")
    else:
        for h in history:
            print(h)

    user_name = input("\nВведите имя (0 = очистить, выход = выйти): ").strip()

    if user_name.lower() == "выход":
        break

    if user_name == "0":
        if os.path.isfile(FILE_NAME):
            os.remove(FILE_NAME)
        history.clear()
        print("История удалена")
        continue

    if user_name != "":
        now_time = datetime.now().strftime("%H:%M")
        text = "[" + now_time + "] " + "Привет, " + user_name + "!"
        history.append(text)

        if len(history) > 5:
            history = history[-5:]

        write_history(history)