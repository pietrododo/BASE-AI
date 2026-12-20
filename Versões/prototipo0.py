import os
os.system('cls' if os.name == 'nt' else 'clear')

from dotenv import load_dotenv
from google import genai
import mysql.connector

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

contagem = 0
pergunta = input("O que você deseja no Banco de Dados?: ")


cliente = genai.Client()

while True:
    if contagem <= 0:
        if pergunta == "":
            break
    else:
        pergunta = input("\n→ ")
        if pergunta == "":
            break
    resposta = cliente.models.generate_content(
    model="gemini-3.8-flash",
    contents=f"Irei mandar uma mensagem perguntado sobre um comando de um banco de dados hipotético, quero que você converta o que eu disser em um comando de mySQL(exemplo: quero ver a tabela veiculos = SELECT * FROM veiculos).Aqui está o arquivo inteiro do banco de dados:{tabela}. Aqui esta a mensagem(retorne só o comando): {pergunta}"
    )
    cursor.execute(resposta.text)
    resultado = cursor.fetchall()
    frase = resposta.text.split()
    if frase[0] == "SELECT":
        if "COUNT(*)" in frase:
            resposta2 = cliente.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'.Caso haja um count, fale junto o número de valores que será {resultado[0][0]}. Aqui está o código: {resposta.text}"
            )
            print(f"\n{resposta2.text}")
        else:
            print(f"\n{resultado}")
    else:
        resposta2 = cliente.models.generate_content(
            model="gemini-3.8-flash",
            contents=f"Irei mandar um comando para você de MySQL, quando eu mandar, eu quero que você retorne apenas uma mensagem de que o comando foi feito. Exemplo: INSERT INTO veiculos values('...'), você retorna apenas: 'Veiculo inserido na tabela veiculos'. Aqui está o código: {resposta.text}"
        )
        print(f"\n{resposta2.text}")
    
    conexao.commit()
    contagem += 1 

cursor.close()
conexao.close()