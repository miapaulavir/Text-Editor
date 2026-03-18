import flet as ft
 
def main(page: ft.Page):
 
    page.title = "The Best Text Editor"
 
    def updateText(e):
 
        text_value = mainTf.value
        characters = len(text_value)
        word_list = text_value.strip().split()
        words = len(word_list)
        wordsText.value = f" Palabras {words}"
        charsText.value = f" Caracteres {characters}"
 
        page.update()
 
    def clearText(e):
        mainTf.value = ""
        wordsText.value = "Palabras contadas : 0"
        charsText.value = "Caracteres contados : 0"
        page.update()
 
    mainTf = ft.TextField( multiline=True, hint_text=" Comienza a escribir ",on_change=updateText)
 
    wordsText = ft.Text(value="Palabras contadas : 0" )
    charsText = ft.Text(value="Caracteres contadas : 0")
    clearButton = ft.ElevatedButton( " Desacerse del texto ", on_click=clearText ) 
    page.add(mainTf, wordsText, charsText, clearButton)
 
ft.run(main)