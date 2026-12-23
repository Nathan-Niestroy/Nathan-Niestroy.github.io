import flet as ft


def main(page: ft.Page):
    page.title = "Nathan Niestroy | Technology & Engineering"

    page.add(
        ft.Text(
            "Hello, World!",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE,
        ),
        ft.Text(
            "Hello, World!",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE,
        ),
        ft.Text(
            "Hello, World!",
            size=30,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE,
        )
    )


ft.run(main)
