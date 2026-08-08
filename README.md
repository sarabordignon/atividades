#  Oficina Python MySQL

Sistema de gestão para oficina mecânica desenvolvido em **Python** com integração ao banco de dados **MySQL** (via `pymysql`). O projeto permite inserir e consultar informações relacionadas ao dia a dia de uma oficina — carros, peças, estoque, funcionários, clientes e serviços — com censura de campos sensíveis na exibição dos dados.

##  Funcionalidades

- **Inserção de dados**: cadastro de carros, peças, estoque, funcionários, pessoas e serviços
- **Exibição de dados**: consulta e listagem de cada uma das entidades acima
- **Censura de informações sensíveis**: campos como placa, ID, CPF, telefone e entre outras são ocultados na exibição, protegendo dados que não devem ser expostos diretamente

##  Tecnologias utilizadas

- Python
- MySQL
- PyMySQL (conexão entre Python e o banco de dados)

##  Estrutura do projeto

```
├── conexao.py              # Configuração e conexão com o banco de dados
├── chamar_def.py           # Arquivo principal, chama as funções do sistema
│
├── inserir_carros.py       # Insere novos carros no banco
├── inserir_estoque.py      # Insere itens no estoque
├── inserir_funcionario.py  # Insere novos funcionários
├── inserir_peca.py         # Insere novas peças
├── inserir_pessoas.py      # Insere novos clientes/pessoas
├── inserir_servico.py      # Insere novos serviços realizados
│
├── exibir_carros.py        # Exibe carros cadastrados 
├── exibir_estoque.py       # Exibe itens do estoque
├── exibir_funcionario.py   # Exibe funcionários cadastrados
├── exibir_peca.py          # Exibe peças cadastradas
├── exibir_pessoas.py       # Exibe pessoas/clientes cadastrados
└── exibir_servico.py       # Exibe serviços cadastrados
```

##  Exemplo de censura de dados

Alguns campos são ocultados na exibição para proteger informações sensíveis, mesmo que ainda sejam consultados no banco:

```python
def exibir_carros(cursor):
    cursor.execute("select id, marca, placa, modelo from carros")
    resultado = cursor.fetchall()

    for id, marca, placa, modelo in resultado:
        print(f"""
    id = **
    marca = {marca}
    placa = *******
    modelo = {modelo}
    """)
```

##  Como executar

1. Configure sua conexão com o MySQL no arquivo `conexao.py`
2. Certifique-se de ter o `pymysql` instalado:
   ```
   pip install pymysql
   ```
3. Execute o arquivo principal:
   ```
   python chamar_def.py
   ```

##  Autora

Projeto desenvolvido por Sara Bordignon como parte do curso **Jovem Programador**.
