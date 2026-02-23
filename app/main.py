import flet as ft

def main(page:ft.Page):
    page.title="Flet - estructuras"
    page.window.min_width=900
    page.window.min_height=600

    estilo_texto1=ft.TextStyle(
        bgcolor="#FF7F50", #fondo de color
        color="#40E0D0", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Times New Roman",
        size=30
    )

    estilo_texto2=ft.TextStyle(
        bgcolor="#FFD700", #fondo de color
        color="#2F4F4F", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=25
    )

    estilo_texto3=ft.TextStyle(
        bgcolor="#32CD32", #fondo de color
        color="#228B22", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Courier New",
        size=22
    )

    texto1=ft.Text("Arriba", style=estilo_texto1)
    texto2=ft.Text("Medio", style=estilo_texto2)
    texto3=ft.Text("Abajo", style=estilo_texto3)
    page.add(texto1,texto2,texto3)

ft.app(target=main)



