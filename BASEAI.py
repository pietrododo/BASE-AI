import os
os.system('cls' if os.name == 'nt' else 'clear')

import customtkinter as ctk
from PIL import Image, ImageEnhance
from dotenv import load_dotenv
from groq import Groq
import mysql.connector
from tabulate import tabulate

# Conexões com o Banco de Dados - PARTE DO VITOR
conexao = mysql.connector.connect(
      host='localhost',
      user='root',
      password='', 
      database='ecommerce_db'
)

cursor = conexao.cursor()

comandos = [
    # DQL (Consulta)
    "SELECT", "WITH",
    
    # DML (Manipulação de Dados)
    "INSERT", "UPDATE", "DELETE", "REPLACE", "LOAD",
    
    # DDL (Definição de Estrutura)
    "CREATE", "ALTER", "DROP", "RENAME", "TRUNCATE",
    
    # DCL (Controle de Acesso)
    "GRANT", "REVOKE",
    
    # TCL (Controle de Transações e Configurações)
    "START", "BEGIN", "COMMIT", "ROLLBACK", "SAVEPOINT", "SET", "LOCK", "UNLOCK",
    
    # Administrativos e de Utilidade
    "SHOW", "DESCRIBE", "DESC", "EXPLAIN", "USE", "HELP", "FLUSH", "RESET", 
    "CHECK", "REPAIR", "OPTIMIZE", "ANALYZE", "PURGE", "KILL",
    
    # Procedimentos Armazenados e Outros
    "CALL", "DO", "PREPARE", "EXECUTE", "DEALLOCATE", "HANDLER", "SIGNAL", "RESIGNAL"
]

cursor.execute("SHOW TABLES")
tabelas = [
    tabela[0] for tabela in cursor.fetchall()
]

banco_inteiro = {}

for tabela in tabelas:
    cursor.execute(f"DESCRIBE {tabela}")
    colunas = [coluna[0] for coluna in cursor.fetchall()]

    cursor.execute(f"SELECT * FROM `{tabela}`")
    registros = cursor.fetchall()

    banco_inteiro[tabela] = {"colunas": colunas, "dados": registros}

load_dotenv()

# Parte do Matheus 

# Configuração inicial do tema da janela (modo escuro)
ctk.set_appearance_mode("Dark")

# Cria a janela principal da aplicação
app = ctk.CTk()
app.title("Base AI")
app.geometry("900x650")
app.minsize(700, 500)

# Configura o layout da janela principal
app.grid_rowconfigure(1, weight=1)
app.grid_columnconfigure(0, weight=1)

# ==================== CARREGAR LOGO (FUNDO E BALÕES) ====================
# Ajuste o nome do arquivo da logo caso seja diferente (ex: logo.png)
caminho_logo = "Dados/logo.png"

img_logo_fundo = None
img_logo_balao = None

if os.path.exists(caminho_logo):
    # 1. Logo para o fundo com opacidade baixa
    img_pil = Image.open(caminho_logo).convert("RGBA")
    # Reduz a opacidade (alpha) para deixar bem sutil no fundo (ex: 15%)
    alpha = img_pil.split()[3]
    alpha = ImageEnhance.Brightness(alpha).enhance(0.12)
    img_pil.putalpha(alpha)
    img_logo_fundo = ctk.CTkImage(light_image=img_pil, dark_image=img_pil, size=(380, 380))

    # 2. Logo pequena para o cabeçalho do balão da IA
    img_pil_pequena = Image.open(caminho_logo)
    img_logo_balao = ctk.CTkImage(light_image=img_pil_pequena, dark_image=img_pil_pequena, size=(16, 16))

# Label de fundo cobrindo toda a janela para a marca d'água
if img_logo_fundo:
    bg_label = ctk.CTkLabel(app, image=img_logo_fundo, text="")
    bg_label.place(relx=0.5, rely=0.5, anchor="center")  # Centralizada na janela

# ==================== 1. CABEÇALHO (HEADER) ====================
header_frame = ctk.CTkFrame(app, height=60, corner_radius=0, fg_color="#121212")
header_frame.grid(row=0, column=0, sticky="nsew")

logo_label = ctk.CTkLabel(header_frame, text=" Base AI", font=("Arial", 18, "bold"), text_color="#38BDF8", image=img_logo_balao if img_logo_balao else None, compound="left")
logo_label.pack(side="left", padx=20, pady=12)

# ==================== 2. ÁREA DE CHAT (SCROLL) ====================
# Definimos fg_color="transparent" para que a marca d'água de fundo apareça levemente por trás do chat
chat_container = ctk.CTkScrollableFrame(app, fg_color="transparent")
chat_container.grid(row=1, column=0, sticky="nsew", padx=15, pady=15)

# Função para criar um balão de mensagem da IA no chat
def criar_mensagem_ia(texto):
    msg_frame = ctk.CTkFrame(chat_container, fg_color="#161823", corner_radius=12, border_width=1, border_color="#7C3AED")
    msg_frame.pack(fill="x", padx=10, pady=5, anchor="w")
    
    header_balao = ctk.CTkFrame(msg_frame, fg_color="transparent")
    header_balao.pack(anchor="w", padx=15, pady=(8, 0))
    
    if img_logo_balao:
        lbl_icone = ctk.CTkLabel(header_balao, image=img_logo_balao, text="")
        lbl_icone.pack(side="left", padx=(0, 5))
        
    lbl_titulo = ctk.CTkLabel(header_balao, text="Base AI", font=("Arial", 11, "bold"), text_color="#A855F7")
    lbl_titulo.pack(side="left")
    
    
    linhas_texto = texto.split("\n")
    total_linhas = len(linhas_texto)
    
    
    max_colunas = max([len(l) for l in linhas_texto]) if linhas_texto else 1
    
    
    altura_caixa = max(60, min(total_linhas * 22, 350))
    
    
    respostaIA = ctk.CTkTextbox(
        msg_frame, 
        font=("Consolas", 12),  
        text_color="#E2E8F0", 
        fg_color="transparent", 
        height=altura_caixa,
        corner_radius=0
    )
    respostaIA.pack(fill="both", expand=True, padx=10, pady=(2, 10))
    respostaIA.insert("1.0", texto)
    respostaIA.configure(state="disabled")




def criar_mensagem_usuario(texto):
    msg_frame = ctk.CTkFrame(chat_container, fg_color="#1E1B2E", corner_radius=12)
    msg_frame.pack(fill="x", padx=10, pady=5, anchor="e")
    
    lbl = ctk.CTkLabel(msg_frame, text=texto, font=("Arial", 13), text_color="white", wraplength=450, justify="left")
    lbl.pack(padx=15, pady=10)

criar_mensagem_ia("Olá! Como posso ajudar a consultar o seu Banco de Dados hoje?")




# Parte do Tidioli

def confirmar_execucao_drop(texto_gerado1, cliente, frase):
    pop = ctk.CTkToplevel(app)
    pop.title("Confirmação de Segurança")
    pop.geometry("400x200")
    pop.attributes("-topmost", True)
    pop.grab_set()

    lbl = ctk.CTkLabel(pop, text="⚠️ ATENÇÃO!\nA IA tentará executar um comando DROP ou DELETE.\nDeseja realmente prosseguir?", font=("Arial", 13, "bold"), text_color="#EF4444")
    lbl.pack(pady=15)

    lbl_cmd = ctk.CTkLabel(pop, text=f"Comando: {texto_gerado1}", font=("Consolas", 11), wraplength=350)
    lbl_cmd.pack(pady=5)

    btn_frame = ctk.CTkFrame(pop, fg_color="transparent")
    btn_frame.pack(pady=15)

    def sim():
        pop.destroy()
        executar_sql(texto_gerado1, cliente, frase)

    def nao():
        pop.destroy()
        criar_mensagem_ia("Ação cancelada pelo usuário. O comando DROP não foi executado.")

    btn_sim = ctk.CTkButton(btn_frame, text="Confirmar", fg_color="#DC2626", hover_color="#B91C1C", command=sim, width=100)
    btn_sim.pack(side="left", padx=10)

    btn_nao = ctk.CTkButton(btn_frame, text="Cancelar", fg_color="#475569", hover_color="#334155", command=nao, width=100)
    btn_nao.pack(side="left", padx=10)




# Parte do Dodô

def executar_sql(texto_gerado1, cliente, frase):
    cursor.execute(texto_gerado1)
    
    if "SELECT" in frase or "SHOW" in frase or "DESCRIBE" in frase:
        resultado = cursor.fetchall()
        if "COUNT(*)" in frase:
            resposta2 = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'.Caso haja um count, fale junto o número de valores que será {resultado[0][0]}. Aqui está o código: {texto_gerado1}"}]
            )
            texto_gerado = resposta2.choices[0].message.content
            respIA = f"{texto_gerado}"
            criar_mensagem_ia(f"* Comando do Banco de Dados *: \n\n{respIA}")
        else:
            # Pega os nomes das colunas da consulta atual
            colunas = [col[0] for col in cursor.description]
            tabela_formatada = tabulate(resultado, headers=colunas, tablefmt="simple")
            
            respIA = tabela_formatada
            criar_mensagem_ia(f"* Comando do Banco de Dados *: \n\n\n\n{respIA}")
    else:
        conexao.commit()
        resposta2 = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'. Aqui está o código: {texto_gerado1}"}]
        )
        texto_gerado = resposta2.choices[0].message.content
        respIA = texto_gerado
    
        criar_mensagem_ia(respIA)



def enviar_erro(cliente, erro):
    if cliente is None:
        criar_mensagem_ia(f"Erro ao conectar com a IA: {erro}")
        return
    try:
        resposta3 = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": f"Enviarei uma mensagem de erro para você. Quero que você retorne apenas uma mensagem dizendo que teve um erro e uma explicação resumida desse erro, como se você fosse uma IA conversando sobre um erro no banco de dados. Aqui está a mensagem de erro : {erro}"}]
        )
        texto_gerado2 = resposta3.choices[0].message.content
        respIA = texto_gerado2
        criar_mensagem_ia(respIA)
    except Exception:
        criar_mensagem_ia(f"Erro ao processar a solicitação: {erro}")


def enviar_mensagem(Event=None):
    pergunta = entry_mensagem.get().strip()
    if not pergunta:
        return
    
    criar_mensagem_usuario(pergunta)
    entry_mensagem.delete(0, "end")
    cliente = None
    try:
        respIA = None
        cliente = Groq()
        
        resposta = cliente.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": f"Irei mandar uma mensagem perguntado sobre um comando de um banco de dados hipotético, quero que você converta o que eu disser em um comando de mySQL(exemplo:mostre-me no banco de dados a tabela veiculos = SELECT * FROM veiculos).Aqui está o arquivo inteiro do banco de dados:{banco_inteiro.items()}.(OBS: se pedir as informações dos funcionarios, mostre a coluna inteira, caso peça 'mostre-me quais funcionarios trabalham no RH', mostre só o nome(isso é um exemplo). Aqui esta a mensagem(retorne só o comando): {pergunta}. Caso eu faça uma PERGUNTA, não retorne só o comando, retorne uma mensagem respondendo a pergunta, não retorne nada relacionado a comando, imagine que você é uma IA de Banco de Dados. Seu nome é BASE AI, não precisa falar seu nome toda hora, apenas se eu perguntar."}]
        )
        texto_gerado1 = (resposta.choices[0].message.content or "").strip()
        frase = texto_gerado1.split()
        if not frase:
            criar_mensagem_ia("Não recebi resposta da IA. Tente novamente.")
            return
        if frase[0].upper() in comandos:
            if "DROP" in frase or "DROP" in texto_gerado1.upper() or "DELETE" in frase or "DELETE" in texto_gerado1.upper():
                confirmar_execucao_drop(texto_gerado1, cliente, frase)
            else:
                executar_sql(texto_gerado1, cliente, frase)
        elif "```sql" in texto_gerado1.lower():
            enviar_erro(cliente, texto_gerado1)
        else:
            criar_mensagem_ia(texto_gerado1)
        
    except Exception as e:
        enviar_erro(cliente, e)



# Parte do Matheus

# ==================== 4. BARRA INFERIOR (INPUT) ====================
input_frame = ctk.CTkFrame(app, height=70, fg_color="transparent")
input_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 15))
input_frame.grid_columnconfigure(0, weight=1)

entry_mensagem = ctk.CTkEntry(input_frame, placeholder_text="Peça ao Base AI: ", height=45, font=("Arial", 14), fg_color="#161823", border_color="#7C3AED")
entry_mensagem.grid(row=0, column=0, sticky="ew", padx=(0, 10))
entry_mensagem.bind("<Return>", enviar_mensagem)

btn_enviar = ctk.CTkButton(input_frame, text="Enviar", width=110, height=45, font=("Arial", 14, "bold"), fg_color="#7C3AED", hover_color="#6D28D9", command=enviar_mensagem)
btn_enviar.grid(row=0, column=1, sticky="e")

app.mainloop()