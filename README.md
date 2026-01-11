# Sistema de Controle de Estoque

Este repositório contém um sistema de controle de estoque desenvolvido em Python, organizado em duas partes:

## 1. Backend (Terminal)
Localizado na pasta `controle_estoque`.

- Implementa toda a regra de negócio do estoque
- Controle de produtos por lote
- Entrada e saída de produtos
- Persistência dos dados em planilha Excel

Consulte o README dentro da pasta para detalhes de uso.

## 2. Aplicação Web (Flask)
Localizada na pasta `estoque_web`.

- Interface web para gerenciamento do estoque
- Desenvolvida com Flask, HTML e CSS
- Consome a lógica de negócio do backend
- Controle visual de validade, alertas e vendas por lote

Consulte o README dentro da pasta para instruções de execução.

## Tecnologias Utilizadas
- Python
- Flask
- Pandas
- HTML / CSS
- Excel (persistência de dados)

## Objetivo do Projeto
Projeto desenvolvido com foco em aprendizado, boas práticas e organização de código, simulando um sistema real de controle de estoque para pequenos comércios.