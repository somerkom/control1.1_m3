import os
from datetime import datetime
import flet as ft

FILE_NAME = "history.txt"


def main(page: ft.Page):
    page.title = "Приветствия"

    history = []

    if os.path.isfile(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            history = [line.strip() for line in f][-5:]

    history_text = ft.Column()
    name_input = ft.TextField(label="Имя")

    def update_view():
        history_text.controls.clear()
        if not history:
            history_text.controls.append(ft.Text("История пустая"))
        else:
            for h in history:
                history_text.controls.append(ft.Text(h))
        page.update()

    def add(e):
        name = name_input.value.strip()
        if name == "":
            return

        now = datetime.now().strftime("%H:%M")
        text = f"[{now}] Привет, {name}!"

        history.append(text)
        if len(history) > 5:
            history.pop(0)

        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for line in history:
                f.write(line + "\n")

        name_input.value = ""
        update_view()

    def clear(e):
        history.clear()
        if os.path.isfile(FILE_NAME):
            os.remove(FILE_NAME)
        update_view()

    page.add(
        ft.Text("Последние приветствия"),
        history_text,
        name_input,
        ft.ElevatedButton("Отправить", on_click=add),
        ft.ElevatedButton("Очистить", on_click=clear),
    )

    update_view()


ft.app(main)