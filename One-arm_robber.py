import random
import flet as ft

SLOT_WIDTH = 100
SLOT_HEIGHT = 200
PADDING = 20
SPACE = 20

WINDOW_WIDTH = SLOT_WIDTH * 4 + PADDING * 2 + SPACE * 2
WINDOW_HEIGHT = 3 * SLOT_HEIGHT + PADDING * 2

POS_SLOTS : dict[int | str, str] = {
    'grape': "🍇",
    'cherry': "🍒",
    'diamond': "💎",
    'BAR': "🎰",
    'gold_bell': "🔔",
    'seven': "7️⃣",
}
    


def make_slot() -> ft.Container:
    return ft.Container(
        width=SLOT_WIDTH,
        height=SLOT_HEIGHT,
        bgcolor=ft.Colors.GREY,
        border_radius=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Text(
            POS_SLOTS[random.choice(list(POS_SLOTS.keys()))],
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

    def roll_slots(_e) -> None:
        for control in page.controls[0].controls[0].controls:
            control.content.value = POS_SLOTS[random.choice(list(POS_SLOTS.keys()))]
            control.update()

    roll_btn = ft.Button(
        content="ROLL", on_click=roll_slots, width=145
    )

    page.add(ft.Column(
        controls=[
                ft.Row(
                controls=[
                    make_slot(),
                    make_slot(),
                    make_slot(),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=SPACE,
            ),
            roll_btn,
        ],
        horizontal_alignment=ft.MainAxisAlignment.CENTER,
        )
    )

ft.run(main)
