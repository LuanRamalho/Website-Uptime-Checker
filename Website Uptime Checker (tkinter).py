import tkinter as tk
import requests

def check_site():
    url = url_entry.get()
    if not url:
        result_label.config(text="Por favor, insira um URL.", fg="#ff6347") # Vermelho coral
        return

    try:
        # Tenta conectar com um tempo limite de 5 segundos
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            result_label.config(text=f"✅ {url} está ATIVO!", fg="#32cd32") # Verde limão
        else:
            result_label.config(text=f"❌ {url} está INATIVO!", fg="#ff4500") # Laranja avermelhado
    except requests.exceptions.RequestException:
        # Captura erros de conexão, como URL incorreta ou site offline
        result_label.config(text=f"❌ Ocorreu um erro ao conectar com {url}.", fg="#ff4500") # Laranja avermelhado

# Configuração da janela principal
root = tk.Tk()
root.title("Verificador de Status de Sites")
root.geometry("500x300")
root.config(bg="#2c3e50") # Azul escuro para o fundo da janela

# Fonte personalizada para um visual mais moderno
custom_font = ("Helvetica", 12, "bold")

# Título da aplicação
title_label = tk.Label(root, text="Verificador de Status de Sites", font=("Helvetica", 16, "bold"), fg="#ecf0f1", bg="#2c3e50") # Branco claro
title_label.pack(pady=20)

# Campo de entrada de URL
url_frame = tk.Frame(root, bg="#34495e") # Azul um pouco mais claro
url_frame.pack(pady=10)

url_label = tk.Label(url_frame, text="Insira o URL:", font=custom_font, fg="#ecf0f1", bg="#34495e")
url_label.pack(side=tk.LEFT, padx=(10, 5))

url_entry = tk.Entry(url_frame, width=40, font=custom_font, bd=0, highlightthickness=0)
url_entry.pack(side=tk.LEFT, padx=(0, 10))

# Botão para verificar o site
check_button = tk.Button(root, text="Verificar", font=custom_font, bg="#3498db", fg="#ffffff", activebackground="#2980b9", bd=0, command=check_site)
check_button.pack(pady=15, ipadx=20, ipady=5)

# Rótulo para exibir o resultado
result_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"), fg="#ffffff", bg="#2c3e50")
result_label.pack(pady=20)

# Loop principal para rodar a aplicação
root.mainloop()