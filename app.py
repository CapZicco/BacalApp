import flet as ft

def main(page: ft.Page):
    page.title = "BacalApp Mobile"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Configurazione finestra moderna
    page.window.width = 400 
    page.window.height = 700

    risultato = ft.Text(size=25, weight="bold", text_align=ft.TextAlign.CENTER)

    def calcola_peso(e):
        try:
            if not txt_peso.value:
                return
            p = float(txt_peso.value.replace(",", ".")) 
            resa = p * 2.8
            risultato.value = f"Resa stimata:\n{resa:.2f} kg"
            risultato.color = ft.Colors.GREEN 
        except ValueError:
            risultato.value = "Inserisci un numero\nvalido!"
            risultato.color = ft.Colors.RED
        page.update()

    txt_peso = ft.TextField(
        label="Kg stoccafisso secco", 
        width=280,
        text_align=ft.TextAlign.CENTER,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_color="#800020" 
    )
    
    # Il nuovo modo di fare i bottoni: ft.Button con ft.Text dentro
    btn_calcola = ft.Button(
        content=ft.Text("CALCOLA PRODUZIONE", weight="bold"),
        on_click=calcola_peso,
        width=280,
        height=50,
        style=ft.ButtonStyle(
            color=ft.Colors.WHITE,
            bgcolor="#800020",
        )
    )

    page.add(
        ft.Text("LOCANDA VENETA", size=16, color=ft.Colors.GREY),
        ft.Text("BACALAPP", size=45, weight="bold", color="#800020"),
        ft.Container(height=30), 
        txt_peso,
        ft.Container(height=10),
        btn_calcola,
        ft.Container(height=40),
        risultato
    )

# Usiamo ft.run come richiesto dal tuo terminale
if __name__ == "__main__":
    ft.run(main)