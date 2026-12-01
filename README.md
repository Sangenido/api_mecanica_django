# API REST - Box 377 Oficina (Django)

API REST em **Django + Django REST Framework** com documentação **Swagger** e uma página simples que consome a API.

## Recursos

| Recurso | Rota | Campos |
|---|---|---|
| Serviços | `/api/servicos/` | id, titulo, descricao, categoria |
| Agendamentos | `/api/agendamentos/` | id, nome_cliente, telefone, servico (FK), data_agendamento, status, observacao |

Tabela principal: `agendamentos` (7 colunas), representada pelo model `Agendamento`.
A tabela `servicos` existe para a chave estrangeira `servico`.

Cada recurso tem os 5 endpoints do CRUD:

| Método | Rota | Ação | Códigos |
|---|---|---|---|
| GET | `/api/<recurso>/` | Consultar tudo | 200 |
| GET | `/api/<recurso>/{id}/` | Consultar por ID | 200, 404 |
| POST | `/api/<recurso>/` | Cadastrar | 201, 400 |
| PUT | `/api/<recurso>/{id}/` | Atualizar | 200, 400, 404 |
| DELETE | `/api/<recurso>/{id}/` | Excluir | 204, 404 (serviço em uso: 409) |

Extra: `GET /api/agendamentos/?status=pendente` filtra por status.

Status válidos: `pendente`, `confirmado`, `cancelado`, `concluido`.

## MVC no Django

O Django usa o padrão **MVT** (Model-View-Template), que é o MVC com outros nomes:

| MVC | Django | Arquivo |
|---|---|---|
| Model | Model | `oficina/models.py` |
| Controller | View | `oficina/views.py` |
| View | Template | `oficina/templates/oficina/index.html` |
| Config | Settings | `config/settings.py` |

## Estrutura

```
api_mecanica_django/
├── manage.py
├── requirements.txt
├── config/                  # configurações do projeto
│   ├── settings.py
│   └── urls.py
└── oficina/                 # app principal
    ├── models.py            # Servico e Agendamento (tabelas)
    ├── serializers.py       # conversão model <-> JSON + validação
    ├── views.py             # ViewSets (CRUD) e página do front
    ├── urls.py              # rotas da API (router)
    ├── front_urls.py        # rota da página inicial
    ├── admin.py             # painel admin do Django
    ├── tests.py             # testes automatizados
    ├── fixtures/dados_iniciais.json
    ├── migrations/
    └── templates/oficina/index.html   # front que mostra os dados
```

## Como rodar

1. Baixe o projeto: `git clone https://github.com/Sangenido/api_mecanica_django.git`
   ou **Code → Download ZIP** e extraia.
2. Abra o terminal na pasta que contém o `manage.py` e rode:

```bash
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python manage.py migrate                    # cria as tabelas
venv\Scripts\python manage.py loaddata dados_iniciais    # carrega dados de exemplo
venv\Scripts\python manage.py runserver
```

Abra no navegador:

- **Front (dados na tela):** http://127.0.0.1:8000/
- **Swagger:** http://127.0.0.1:8000/api/docs/
- **Admin Django:** http://127.0.0.1:8000/admin/ (antes, rode `venv\Scripts\python manage.py createsuperuser`)

## Testes

```bash
venv\Scripts\python manage.py test
```

Cobrem os 5 endpoints do CRUD, 404, validações (campo obrigatório, status inválido, data inválida, serviço inexistente), bloqueio do PATCH e o filtro por status.

## Banco de dados

Usa **SQLite** (arquivo `db.sqlite3`, criado pelo `migrate`; não precisa instalar nada).
