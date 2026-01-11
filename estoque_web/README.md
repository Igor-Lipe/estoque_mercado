# Controle de Estoque com Flask

Este projeto é uma aplicação web simples de **controle de estoque**, desenvolvida em **Python com Flask**, com foco em aprendizado prático e aplicação de regras de negócio comuns em sistemas reais.

O sistema permite cadastrar produtos, controlar lotes com validade, registrar entradas e saídas de estoque e acompanhar o valor total armazenado de forma clara e organizada.

---

## Objetivo do Projeto

O objetivo principal deste projeto é:

* Praticar o uso do **Flask** para desenvolvimento web
* Aplicar regras de negócio como controle de estoque e validade
* Organizar o código separando responsabilidades
* Criar uma aplicação funcional, simples e fácil de entender

Este projeto é ideal para fins de **estudo**, **portfólio** e evolução como desenvolvedor júnior.

---

## Tecnologias Utilizadas

* Python 3
* Flask
* Pandas
* HTML5
* CSS3
* Jinja2
* Excel (.xlsx) como base de dados local

---

## Estrutura do Projeto

```
controle-estoque/
│
├── app.py                # Arquivo principal do Flask (rotas)
├── estoque.py            # Regras de negócio e controle do estoque
│
├── dados/
│   └── estoque.xlsx      # Base de dados do estoque
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── cadastrar.html
│   ├── estoque.html
│   ├── produto.html
│   ├── novo_lote.html
│   └── saida.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## Funcionalidades

### Cadastro de Produtos

* Código único
* Nome
* Categoria
* Preço
* Lote inicial
* Data de validade
* Quantidade inicial

### Controle por Lotes

* Cada produto pode ter múltiplos lotes
* Cada lote possui validade e quantidade próprias

### Entrada de Estoque

* Cadastro de novos lotes para produtos existentes
* Não permite lotes duplicados

### Saída / Venda de Produtos

* Venda em múltiplos lotes simultaneamente
* Valida automaticamente a quantidade disponível
* Remove o lote quando a quantidade chega a zero

### Alertas de Validade

* Indicação de produtos vencidos
* Indicação de produtos próximos do vencimento (menos de 10 dias)

### Valor Total do Estoque

* Cálculo automático do valor total do estoque
* Exibido no topo da aplicação em tempo real

---

## Regras de Negócio

* Não é permitido cadastrar dois produtos com o mesmo código
* Não é permitido cadastrar dois lotes iguais para o mesmo produto
* Não é permitido vender mais do que a quantidade disponível
* Campos vazios na venda são ignorados
* Caso nenhuma quantidade seja informada, a venda é cancelada

---

## Feedback ao Usuário

O sistema exibe mensagens claras para o usuário:

* Mensagens de sucesso (ex: venda registrada com sucesso)
* Mensagens de erro (ex: quantidade insuficiente no lote)

Essas mensagens ajudam a tornar a aplicação mais amigável e fácil de usar.

---

## Como Executar o Projeto

1. Clone o repositório
2. Instale as dependências:

   ```bash
   pip install flask pandas openpyxl
   ```
3. Execute a aplicação:

   ```bash
   python app.py
   ```
4. Acesse no navegador:

   ```
   http://127.0.0.1:5000
   ```

---

## Observações Finais

Este projeto foi desenvolvido com foco em **aprendizado prático**, utilizando boas práticas básicas de organização e clareza no código. Ele pode ser facilmente expandido para uso com banco de dados, autenticação de usuários e relatórios.

---

## Autor

Projeto desenvolvido por **Igor Felipe Nunes de Lima**, com foco em evolução como desenvolvedor e prática de backend com Python e Flask.