import io
import webbrowser
import requests
import customtkinter as ctk
from PIL import Image, ImageTk
from Bot.IBot import IBot
from Bot.SeleniumBot import SeleniumBot


class OlxPanel(ctk.CTk):
    def __init__(self,DabaseBot:IBot):
        super().__init__()

        self.title('Painel OLX')
        self.geometry('900x650')

        ctk.set_appearance_mode('dark')

        top = ctk.CTkFrame(self)
        top.pack(fill='x', padx=10, pady=10)

        self.query_entry = ctk.CTkEntry(top, placeholder_text='Produto...')
        self.query_entry.pack(side='left', fill='x', expand=True, padx=5)

        self.state_entry = ctk.CTkEntry(top, width=80, placeholder_text='UF')
        self.state_entry.pack(side='left', padx=5)

        self.search_btn = ctk.CTkButton(top, text='Buscar', command=self.search)
        self.search_btn.pack(side='left', padx=5)

        self.results_frame = ctk.CTkScrollableFrame(self)
        self.results_frame.pack(fill='both', expand=True, padx=10, pady=10)

        self.bot = DabaseBot
        self.img_refs = []

    def search(self):
        self.clear_results()

        query = self.query_entry.get().strip() or 'pc'
        state = self.state_entry.get().strip().lower() or 'sp'

        try:
            products = self.bot.execute(query, state)
        except Exception as e:
            self.show_message(f'Erro: {e}')
            return

        if not products:
            self.show_message('Nenhum resultado encontrado')
            return

        for p in products:
            self.create_card(p)

    def clear_results(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        self.img_refs.clear()

    def show_message(self, text):
        ctk.CTkLabel(self.results_frame, text=text).pack(pady=20)

    def create_card(self, product):
        frame = ctk.CTkFrame(self.results_frame)
        frame.pack(fill='x', padx=5, pady=6)

        container = ctk.CTkFrame(frame, fg_color='transparent')
        container.pack(fill='both', expand=True, padx=10, pady=10)

        container.grid_columnconfigure(1, weight=1)

        titulo = product.get('titulo', 'Sem título')
        valor = product.get('valor', 'N/A')
        link = product.get('link', '#')
        imagem = product.get('imagem')

        if imagem:
            try:
                resp = requests.get(imagem, timeout=5)
                img = Image.open(io.BytesIO(resp.content)).resize((140, 110))
                img = ImageTk.PhotoImage(img)

                img_label = ctk.CTkLabel(container, image=img, text='')
                img_label.grid(row=0, column=0, padx=10)

                self.img_refs.append(img)
            except:
                pass

        info = ctk.CTkFrame(container, fg_color='transparent')
        info.grid(row=0, column=1, sticky='nsew')

        ctk.CTkLabel(info,text=titulo,wraplength=500,justify='left',anchor='w', font=ctk.CTkFont(size=16, weight='bold')).pack(anchor='w')

        ctk.CTkLabel(info,text=valor,text_color='#00e676',font=ctk.CTkFont(size=20, weight='bold')).pack(anchor='w', pady=5)

        ctk.CTkButton(info,text='Abrir anúncio',width=120,command=lambda: webbrowser.open(link)).pack(anchor='e')

if __name__ == '__main__':
    bot = SeleniumBot()
    app = OlxPanel(bot)
    app.mainloop()