# Importações

import os
os.system('cls' if os.name == 'nt' else 'clear')

import customtkinter as tk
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

# Função do Backend do Programa

def funcao_IA():
    pergunta = campo_pergunta.get()

    cliente = genai.Client()

    resposta = cliente.models.generate_content(
    model="gemini-3.8-flash",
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
            respostaIA.configure(text=f"\n{resposta2.text}")
        else:
            lTabela = f""
            for linha in resultado:
                lTabela += f"{linha}\n"
            respostaIA.configure(text=lTabela)
    else:
        resposta2 = cliente.models.generate_content(
            model="gemini-3.8-flash",
            contents=f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'. Aqui está o código: {resposta.text}"
        )
        respostaIA.configure(text=f"\n{resposta2.text}")
    
    conexao.commit()



# Interface



# Tema
tk.set_appearance_mode("dark")

# Criação da Interface
app = tk.CTk()
app.title("Base AI")
app.geometry("800x500")

# Label
label_pergunta = tk.CTkLabel(app, text="O que você deseja no Banco de Dados?:")
label_pergunta.pack(pady=(150,0))

# Input
campo_pergunta = tk.CTkEntry(app, width=500, placeholder_text="Peça ao Base AI")
campo_pergunta.pack(pady=10)

# Button

botao = tk.CTkButton(app, fg_color=("#7C3AED", "#6D28D9"), hover_color=("#C084FC", "#A855F7"), text="Enviar", command=funcao_IA)
botao.pack(pady=10)
# Resposta da IA

respostaIA = tk.CTkLabel(app, text="")
respostaIA.pack(pady=30)

app.mainloop()