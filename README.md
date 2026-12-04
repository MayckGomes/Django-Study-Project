# TaskManager

Um gerenciador de tarefas simples desenvolvido em **Django** como projeto de **estudos e aprendizado** do framework.

## Sobre o projeto

Este projeto foi criado com o objetivo de praticar os fundamentos do Django, incluindo:

- Estrutura de projetos e apps (`config` e `tasks`)
- Rotas e views
- Templates HTML com herança (`base.html`)
- Formulários com proteção CSRF
- Operações de CRUD (criar, listar, editar e excluir tarefas)
- Banco de dados SQLite

## Estrutura do projeto

```text
TaskManager/
├── config/          # Configurações principais do projeto Django
├── tasks/           # App responsável pelo gerenciamento de tarefas
├── templates/       # Templates HTML (base, listagem, criação, edição e exclusão)
├── db.sqlite3       # Banco de dados SQLite
└── manage.py        # Utilitário de linha de comando do Django
```

## Como rodar o projeto

### 1. Pré-requisitos

- **Python 3** instalado na máquina.

### 2. Ativar o ambiente virtual

No **Windows (PowerShell)**:

```powershell
.\.venv\Scripts\Activate.ps1
```

No **Windows (CMD)**:

```cmd
.venv\Scripts\activate.bat
```

No **Linux / macOS**:

```bash
source .venv/bin/activate
```

> Caso ainda não tenha criado o ambiente virtual ou precise instalar o Django:
> ```bash
> python -m venv .venv
> pip install django
> ```

### 3. Aplicar as migrações

```bash
python manage.py migrate
```

### 4. Iniciar o servidor de desenvolvimento

```bash
python manage.py runserver
```

### 5. Acessar no navegador

Abra o navegador e acesse:

- **Lista de tarefas:** `http://127.0.0.1:8000/tasks/`
- **Criar tarefa:** `http://127.0.0.1:8000/tasks/create`
