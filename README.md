# API REST - Box 377 Oficina (Django)

API REST em **Django + Django REST Framework** com documentação **Swagger** e uma página simples que consome a API.

## Recursos

| Recurso | Rota | Campos |
|---|---|---|
| Serviços | `/api/servicos/` | id, titulo, descricao, categoria |
| Agendamentos | `/api/agendamentos/` | id, nome_cliente, telefone, servico (FK), data_agendamento, status, observacao |

Cada recurso tem CRUD completo:

| Método | Rota | Ação | Códigos |
|---|---|---|---|
| GET | `/api/<recurso>/` | Lista tudo | 200 |
| GET | `/api/<recurso>/{id}/` | Busca por ID | 200, 404 |
| POST | `/api/<recurso>/` | Cadastra | 201, 400 |
| PUT / PATCH | `/api/<recurso>/{id}/` | Atualiza (total / parcial) | 200, 400, 404 |
| DELETE | `/api/<recurso>/{id}/` | Exclui | 204, 404 (serviço em uso: 409) |

Extra: `GET /api/agendamentos/?status=pendente` filtra por status.

Status válidos: `pendente`, `confirmado`, `cancelado`, `concluido`.

## Estrutura (MVT do Django)

```
api_django/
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

```bash
git clone <URL-do-repositorio>
cd api_django

python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt

python manage.py migrate                    # cria as tabelas
python manage.py loaddata dados_iniciais    # carrega dados de exemplo
python manage.py runserver
```

Abra no navegador:

- **Front (dados na tela):** http://127.0.0.1:8000/
- **Swagger:** http://127.0.0.1:8000/api/docs/
- **Admin Django:** http://127.0.0.1:8000/admin/ (antes, rode `python manage.py createsuperuser`)

## Testes

```bash
python manage.py test
```

Cobrem os 5 comandos do CRUD, 404, validações (campo obrigatório, status inválido, data inválida, serviço inexistente) e o filtro por status.

## Banco de dados

Por padrão usa **SQLite** (arquivo `db.sqlite3`, sem instalar nada).

Para usar **MySQL**:

1. Crie o banco vazio: `CREATE DATABASE bd_mecanica_django CHARACTER SET utf8mb4;`
2. `pip install mysqlclient`
3. Defina as variáveis e rode `migrate` de novo:
   ```bash
   set DB_ENGINE=mysql
   set DB_NAME=bd_mecanica_django
   set DB_USER=root
   set DB_PASSWORD=
   python manage.py migrate
   python manage.py loaddata dados_iniciais
   ```

> O Django 5.2 exige **MySQL 8.0.11+ ou MariaDB 10.5+**. O MariaDB 10.4 que vem em versões antigas do XAMPP **não funciona**.
