import random
import flet as ft

SLOT_WIDTH = 100
SLOT_HEIGHT = 200
PADDING = 20
SPACE = 20

WINDOW_WIDTH = SLOT_WIDTH * 4 + PADDING * 2 + SPACE * 2
WINDOW_HEIGHT = 3 * SLOT_HEIGHT + PADDING * 2

POS_SLOTS : dict[int | str, str] = {
    1: "🍇",
    2: "🍇",
    3: "🍇",
    4: "🍒",
    5: "🍒",
    6: "💎",
    "another": "🍒",
}
    


def make_slot() -> ft.Container:
    return ft.Container(
        width=SLOT_WIDTH,
        height=SLOT_HEIGHT,
        bgcolor=ft.Colors.GREY,
        border_radius=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Text(
            POS_SLOTS[random.randint(1, 6)],
            size=60,
        ),
    )


def main(page: ft.Page):
    """Головна функція, яка виконується при запуску програми."""
    page.title = "One-arm robber"
    page.window.width = WINDOW_WIDTH
    page.window.height = WINDOW_HEIGHT
    page.window.resizable = False
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.add(ft.Row(
        controls=[
            make_slot(),
            make_slot(),
            make_slot(),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=SPACE,
    ),
    )


ft.run(main)
