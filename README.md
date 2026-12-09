# Cadastro de Clientes com Flask

Formulário web simples feito com Flask onde o usuário informa nome, telefone e e-mail. Os dados enviados são validados e armazenados em um arquivo JSON local.

## Funcionalidades

- Formulário de cadastro com nome, telefone e e-mail
- Validação dos campos obrigatórios (campos vazios ou só com espaços são rejeitados)
- Armazenamento dos dados em `dados.json`
- Criação automática do arquivo na primeira vez que um cadastro é enviado
- Tratamento de arquivo JSON inexistente ou corrompido

## Tecnologias

- Python 3
- Flask
- HTML (template Jinja2)
- CSS
- JSON

## Estrutura do projeto

```
crud-flask/
├── static/
│   ├── fonts/          # Fontes usadas na página
│   └── style.css       # Estilos do formulário
├── templates/
│   └── index.html      # Página com o formulário
├── app.py              # Aplicação Flask (rotas e leitura/gravação do JSON)
├── dados.json          # Cadastros salvos (gerado automaticamente)
└── README.md
```

## Como executar

1. Clone ou baixe o projeto e entre na pasta:

   ```bash
   cd crud-flask
   ```

2. (Opcional) Crie e ative um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate         # Windows
   ```

3. Instale o Flask:

   ```bash
   pip install flask
   ```

4. Rode a aplicação:

   ```bash
   python app.py
   ```

5. Acesse no navegador: <http://127.0.0.1:5000>

## Como funciona

1. A rota `/` exibe o formulário (`index.html`).
2. Ao enviar, o formulário faz um `POST` para `/enviar`.
3. A aplicação valida os três campos. Se algum estiver vazio, retorna erro `400`.
4. Se estiver tudo certo, o cliente é adicionado à lista em `dados.json` e o usuário é redirecionado de volta ao formulário.

## Formato dos dados

O arquivo `dados.json` guarda uma lista de clientes:

```json
[
    {
        "nome": "Maria Silva",
        "telefone": "85999999999",
        "email": "maria@exemplo.com"
    }
]
```

## Possíveis melhorias

- Exibir mensagens de erro e sucesso na própria página com `flash()`
- Validar o formato do e-mail e do telefone
- Página para listar os cadastros
- Migrar de JSON para SQLite caso haja muitos acessos simultâneos

## Autor

Desenvolvido por Samuel.