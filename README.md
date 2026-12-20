# BASE-AI

Aplicação desktop em **Python** com interface gráfica escura em `CustomTkinter` que converte pedidos em linguagem natural para comandos **MySQL** usando IA (API da Groq), exibe resultados em tabelas formatadas no chat e pede confirmação antes de executar comandos `DROP` ou `DELETE`.

## Funcionalidades

- Tradução de perguntas em português para consultas e comandos SQL (`SELECT`, `INSERT`, `UPDATE`, `CREATE`, `ALTER`, etc.).
- Visualização dos resultados em formato tabular dentro da interface (`tabulate`).
- Janela de confirmação de segurança para comandos `DROP` e `DELETE`.
- Explicação simplificada de erros de banco de dados retornados durante a execução.
- Tratamento de inicialização do cliente de IA e respostas vazias/blocos markdown SQL.
- Bancos SQL fictícios prontos para teste (`bd-exemplo.txt` e `Dados/bd_exemplo.txt`).

## Estrutura do projeto

- `BASEAI.py`: aplicação principal com interface gráfica, integração com Groq e MySQL.
- `.env.example`: modelo de arquivo de variáveis de ambiente.
- `.gitignore`: impede o envio acidental do `.env` e arquivos temporários ao Git.
- `Dados/logo.png`: identidade visual usada no cabeçalho, nos balões de resposta e no fundo.
- `Dados/bd_exemplo.txt`: script SQL de exemplo de um ERP fictício.
- `bd-exemplo.txt`: script SQL de exemplo de um e-commerce fictício (`ecommerce_db`).
- `Versões/`: protótipos anteriores corrigidos para registro da evolução do projeto.

## Como executar localmente

1. **Pré-requisitos:** Python 3.10+, servidor MySQL local e uma chave gratuita da [API da Groq](https://console.groq.com/).
2. **Crie o banco de exemplo:** importe o script `bd-exemplo.txt` no seu MySQL para criar o banco `ecommerce_db`.
3. **Instale as dependências:**
   ```bash
   pip install customtkinter pillow python-dotenv groq mysql-connector-python tabulate
   ```
4. **Configure a chave de API:** copie `.env.example` para `.env` na raiz do projeto (este arquivo já é ignorado pelo `.gitignore`) e preencha:
   ```env
   GROQ_API_KEY="sua_chave_aqui"
   ```
   *(Caso não saiba gerar a chave, confira [este tutorial](https://youtu.be/vBHg939Wg6A?si=dXkKq-QTq6q6m4Hm).)*
5. **Ajuste a conexão (se necessário):** em `BASEAI.py`, revise `host`, `user`, `password` e `database` de acordo com seu MySQL local.
6. **Inicie o programa:**
   ```bash
   python BASEAI.py
   ```

## Avisos de uso e segurança

- **Nunca suba arquivos `.env` ou chaves de API** para repositórios públicos.
- Os dados de contexto do banco são enviados à API da LLM configurada — **utilize apenas em bancos de estudo/teste**, nunca com dados reais ou sensíveis.
- Revise sempre os comandos gerados antes de executá-los em bancos importantes.