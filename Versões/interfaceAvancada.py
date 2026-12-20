import os
os.system('cls' if os.name == 'nt' else 'clear')

import customtkinter as ctk
from dotenv import load_dotenv
from google import genai
import mysql.connector

# Conexões com o Banco de Dados

conexao = mysql.connector.connect(
      host='localhost',
      user='root',
      password='', 
      database='testeIA'
)

cursor = conexao.cursor()
tbl = "select * from veiculos"

tabel = cursor.execute(tbl)
tabela = cursor.fetchall()

load_dotenv()

# Configuração inicial do tema da janela (modo escuro)
ctk.set_appearance_mode("Dark")

# Cria a janela principal da aplicação
app = ctk.CTk()
app.title("Base AI")  # Define o título da janela
app.geometry("900x650")  # Define o tamanho inicial da janela (largura x altura)
app.minsize(700, 500)  # Define o tamanho mínimo que a janela pode ter

# Configura o layout da janela principal para expandir o conteúdo do meio
app.grid_rowconfigure(1, weight=1)
app.grid_columnconfigure(0, weight=1)

# ==================== 1. CABEÇALHO (HEADER) ====================
# Cria um container no topo da tela para o cabeçalho
header_frame = ctk.CTkFrame(app, height=60, corner_radius=0, fg_color="#121212")
header_frame.grid(row=0, column=0, sticky="nsew")  # Posiciona o cabeçalho na linha 0

# Cria o texto do logotipo/título dentro do cabeçalho
logo_label = ctk.CTkLabel(header_frame, text="Base AI", font=("Arial", 18, "bold"), text_color="#38BDF8")
logo_label.pack(side="left", padx=20, pady=12)  # Posiciona o texto à esquerda do cabeçalho

# ==================== 2. ÁREA DE CHAT (SCROLL) ====================
# Cria uma área de rolagem vertical onde as mensagens do chat vão aparecer
chat_container = ctk.CTkScrollableFrame(app, fg_color="#090A0F")
chat_container.grid(row=1, column=0, sticky="nsew", padx=15, pady=15)  # Posiciona o chat na linha 1

# Função para criar um balão de mensagem da IA no chat (Modificado para usar CTkTextbox permitindo seleção de texto)
def criar_mensagem_ia(texto):
    msg_frame = ctk.CTkFrame(chat_container, fg_color="#161823", corner_radius=12, border_width=1, border_color="#7C3AED")
    msg_frame.pack(fill="x", padx=10, pady=5, anchor="w")  # Alinha o balão da IA à esquerda
    
    lbl_titulo = ctk.CTkLabel(msg_frame, text="Base AI", font=("Arial", 11, "bold"), text_color="#A855F7")
    lbl_titulo.pack(anchor="w", padx=15, pady=(8, 0))
    
    # Calcula a altura baseada no tamanho do texto para a caixa se adaptar bem
    linhas = max(1, len(texto.split("\n")) + int(len(texto) / 60))
    altura_caixa = min(linhas * 20, 200)
    
    respostaIA = ctk.CTkTextbox(
        msg_frame, 
        font=("Arial", 13), 
        text_color="#E2E8F0", 
        fg_color="transparent", 
        height=altura_caixa,
        corner_radius=0
    )
    respostaIA.pack(fill="x", padx=10, pady=(2, 10))
    respostaIA.insert("1.0", texto)
    respostaIA.configure(state="disabled") # Torna o texto selecionável e copiável, mas impede edição manual

# Função para criar um balão de mensagem do usuário no chat
def criar_mensagem_usuario(texto):
    msg_frame = ctk.CTkFrame(chat_container, fg_color="#1E1B2E", corner_radius=12)
    msg_frame.pack(fill="x", padx=10, pady=5, anchor="e")  # Alinha o balão do usuário à direita
    
    lbl = ctk.CTkLabel(msg_frame, text=texto, font=("Arial", 13), text_color="white", wraplength=450, justify="left")
    lbl.pack(padx=15, pady=10)

# Exibe a mensagem inicial de boas-vindas da IA assim que o programa abre
criar_mensagem_ia("Olá! Como posso ajudar a consultar o seu Banco de Dados hoje?")

# ==================== 3. FUNÇÃO DE ENVIO DE MENSAGEM ====================

    
def enviar_mensagem(event=None):
    try:
        pergunta = entry_mensagem.get()
        respIA = None
        cliente = genai.Client()
        
        resposta = cliente.models.generate_content(
        model="gemini-3.1-pro-preview",
        contents=f"Irei mandar uma mensagem perguntado sobre um comando de um banco de dados hipotético, quero que você converta o que eu disser em um comando de mySQL(exemplo: quero ver a tabela veiculos = SELECT * FROM veiculos).Aqui está o arquivo inteiro do banco de dados:{tabela}. Aqui esta a mensagem(retorne só o comando): {pergunta}"
        )
        cursor.execute(resposta.text)
        resultado = cursor.fetchall()
        frase = (resposta.text or "").split()
        if not frase:
            return
        if frase[0].upper() == "SELECT":
            if "COUNT(*)" in frase:
                resposta2 = cliente.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'.Caso haja um count, fale junto o número de valores que será {resultado[0][0]}. Aqui está o código: {resposta.text}"
                )
                respIA = f"\n{resposta2.text}"
            else:
                lTabela = f""
                for linha in resultado:
                    lTabela += f"{linha}\n"
                respIA = lTabela
        else:
            resposta2 = cliente.models.generate_content(
                model="gemini-3.1-pro-preview",
                contents=f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'. Aqui está o código: {resposta.text}"
            )
            respIA = f"\n{resposta2.text}"

            criar_mensagem_ia(respIA)
            
    except Exception as e:
        if "This model is currently experiencing high demand" in str(e):
            criar_mensagem_ia(f"Erro ao processar a requisição: Demanda de API muito alta. Por favor, tente novamente depois")
        elif "You exceeded your current quota" in str(e):
            criar_mensagem_ia(f"Erro ao processar a requisição: Você excedeu seu limite de perguntas! Volte mais tarde!")
        else:
            criar_mensagem_ia(f"Erro ao processar a requisição: {e}")

# ==================== 4. BARRA INFERIOR (INPUT) ====================
# Cria um container na parte inferior para agrupar a caixa de texto e o botão
input_frame = ctk.CTkFrame(app, height=70, fg_color="transparent")
input_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 15))  # Posiciona na linha 2
input_frame.grid_columnconfigure(0, weight=1)

# Cria a caixa de texto onde o usuário digita a mensagem
entry_mensagem = ctk.CTkEntry(input_frame, placeholder_text="Peça ao Base AI: ", height=45, font=("Arial", 14), fg_color="#161823", border_color="#7C3AED")
entry_mensagem.grid(row=0, column=0, sticky="ew", padx=(0, 10))
entry_mensagem.bind("<Return>", enviar_mensagem)  # Permite enviar a mensagem pressionando a tecla "Enter"

# Cria o botão de "Enviar"
btn_enviar = ctk.CTkButton(input_frame, text="Enviar", width=110, height=45, font=("Arial", 14, "bold"), fg_color="#7C3AED", hover_color="#6D28D9", command=enviar_mensagem)
btn_enviar.grid(row=0, column=1, sticky="e")

# Inicia o loop principal para manter a janela aberta e interativa
app.mainloop()