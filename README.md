# Task Manager API

Gerenciador de tarefas simples com Flask, autenticação JWT e SQLite.

## Funcionalidades

- Cadastro e login de usuários (senhas com bcrypt)
- Autenticação por token JWT
- Criar, listar, atualizar (título / concluída) e excluir tarefas
- Interface web simples

## Como rodar

```bash
git clone https://github.com/Berganty-Sec/task-manager-api.git
cd task-manager-api
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

### Variáveis de ambiente

Copie `.env.example` para `.env` e preencha `SECRET_KEY` e `JWT_SECRET_KEY`
com valores aleatórios longos:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

- `python run.py` (desenvolvimento): se as chaves não estiverem definidas, o app
  gera chaves temporárias e avisa. Os logins deixam de valer quando o servidor reinicia.
- `wsgi.py` (produção, por exemplo com gunicorn): o app **não inicia** sem as chaves.
  Não existe chave padrão fixa no código.

### Executar

```bash
python run.py
```

Abra http://127.0.0.1:5000. No Windows, `start.bat` faz os passos de ativar o
ambiente, abrir o navegador e iniciar o servidor.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| POST | `/auth/register` | Cria usuário (`username`, `password`) |
| POST | `/auth/login` | Retorna `access_token` |
| GET / POST | `/tasks/` | Lista ou cria tarefas (requer token) |
| GET / PATCH / DELETE | `/tasks/<id>` | Consulta, atualiza ou exclui tarefa (requer token) |
| GET | `/health` | Verificação de saúde |

## Estrutura

```text
app/
├── models/        Modelos User e Task (SQLAlchemy)
├── routes/        Blueprints de autenticação e tarefas
├── static/        Interface web (ui.html)
├── config.py      Configuração lida do ambiente
└── extensions.py  Instâncias de SQLAlchemy e JWT
run.py             Servidor de desenvolvimento
wsgi.py            Ponto de entrada para produção
```

## Tecnologias

Python · Flask · Flask-JWT-Extended · SQLAlchemy · SQLite · HTML / CSS / JavaScript

## Autor

João Pedro Bergamim ([Berganty-Sec](https://github.com/Berganty-Sec))
