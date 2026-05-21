import random
import flet as ft

SLOT_WIDTH = 100
SLOT_HEIGHT = 200
PADDING = 20
SPACE = 10

WINDOW_WIDTH = SLOT_WIDTH * 4 + PADDING * 2 + SPACE * 2
WINDOW_HEIGHT = 3 * SLOT_HEIGHT + PADDING * 2

POS_SLOTS : dict[int | str, str] = {
    'grape': "🍇",
    'cherry': "🍒",  
    'BAR': "🎰",
    'gold_bell': "🔔",
    'diamond': "💎",
    'seven': "7️⃣",
}
WEIGHTS = [0.3, 0.25, 0.2, 0.15, 0.07, 0.03]

VALUE_MODIFIER = {
    'grape2-3': 1.5,
    'cherry2-3': 2.0,
    'BAR2-3': 5.0,
    'gold_bell2-3': 10.0,
    'diamond2-3': 20.0,
    'seven2-3': 50.0
}


def make_slot() -> ft.Container:
    return ft.Container(
        width=SLOT_WIDTH,
        height=SLOT_HEIGHT,
        bgcolor=ft.Colors.GREY,
        border_radius=10,
        alignment=ft.Alignment.CENTER,
        content=ft.Text(
            "",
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

    def button_click(money, e):
        roll_slots(e)
        make_bet(money)

    def roll_slots(_e) -> None:
        for control in page.controls[2].controls[0].controls:
            control.content.value = POS_SLOTS[random.choices(list(POS_SLOTS.keys()), weights=WEIGHTS, k=1)[0]]
            control.update()

    roll_btn = ft.Button(
        content="ROLL", on_click=button_click(int(money)), width=145
    )
    money = 200
    bet_field =  ft.TextField(hint_text=f"зробити ставку 1-{money//4}")

    def update_ui(money) -> ft.Container:
        money_txt = ft.Container(
            content=ft.Text(f"Доступні кошти {money}"),
            padding=10,
            alignment=ft.Alignment.TOP_RIGHT,
        )
        page.update()
        return money_txt
        
    


    def make_bet(money: int) -> None:
        try:
            bet = int(bet_field.value)
        except ValueError:
            bet_field.value = ""
            bet_field.hint_text = f"Невірна ставка! Введіть число від 1 до {money//4}"
            bet_field.update()
            return
        if bet < 1 or bet > money//4 or not bet_field.value.isdigit() or not bet_field.value:
            bet_field.value = ""
            bet_field.hint_text = f"Невірна ставка! Введіть число від 1 до {money//4}"
            bet_field.update()
        
        else:
            money -= bet
            bet_field.value = ""
            bet_field.hint_text = f"зробити ставку 1-{money//4}"
            bet_field.update()
            update_ui(money)


    page.add(
        update_ui(money),
        bet_field,  
        ft.Column(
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
