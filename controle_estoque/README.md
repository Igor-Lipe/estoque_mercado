# Sistema de Controle de Estoque em Python

## Descrição

Projeto simples desenvolvido em Python para controle de estoque utilizando planilhas Excel. O sistema permite cadastrar produtos, controlar entrada e saída de mercadorias e gerar relatórios básicos diretamente pelo terminal.

O objetivo é praticar Python aplicado a um cenário real, muito comum em empresas que utilizam planilhas no dia a dia.

---

## Funcionalidades

* Cadastro de produtos
* Entrada de estoque
* Saída de estoque (sem permitir estoque negativo)
* Visualização do estoque atual
* Relatório de produtos com estoque baixo
* Cálculo do valor total em estoque

Todas as informações são salvas automaticamente em um arquivo Excel (`estoque.xlsx`).

---

## Tecnologias utilizadas

* Python 3
* pandas
* openpyxl

---

## Estrutura do projeto

```text
controle_estoque/
│
├── main.py          # Arquivo principal (menu do sistema)
├── estoque.py       # Regras de negócio e controle do estoque
├── relatorios.py    # Geração de relatórios
├── requirements.txt # Dependências do projeto
├── estoque.xlsx     # Planilha de dados (gerada automaticamente)
└── README.md
```

---

## Como executar o projeto

1. Clone este repositório
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o arquivo principal:

```bash
python main.py
```

Ao rodar o sistema pela primeira vez, o arquivo `estoque.xlsx` será criado automaticamente.

---

## Objetivo do projeto

Este projeto foi desenvolvido com foco em aprendizado e prática, simulando um sistema simples de controle de estoque que poderia ser utilizado em pequenos comércios.

Ele demonstra conceitos básicos de:

* Manipulação de planilhas com Python
* Regras de negócio
* Organização de código
* Uso de terminal para interação com o usuário.
