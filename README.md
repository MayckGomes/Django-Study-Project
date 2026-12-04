<div align="center">

<h1>Task<span style="color: #3b82f6;">Manager</span></h1>

<p>
  <strong>Gerenciador de tarefas simples desenvolvido em Django</strong><br />
  Projeto criado para <strong>estudos e aprendizado</strong> do framework.
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Django-Framework-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
</p>

</div>

---

## Sobre o projeto

Este projeto foi desenvolvido com foco em praticar os conceitos fundamentais do **Django**, incluindo:

- Estrutura de projetos e apps (`config` e `tasks`)
- Mapeamento de rotas (`urls.py`) e `views`
- Herança de templates HTML (`base.html`)
- Formulários com proteção CSRF
- Operações de CRUD (criar, listar, editar e excluir tarefas)
- Persistência de dados com **SQLite**

---

## Rotas disponíveis

| Rota | Método(s) | Descrição |
| :--- | :--- | :--- |
| `/` | `GET` | Página inicial de boas-vindas |
| `/tasks/` | `GET` | Lista todas as tarefas cadastradas |
| `/tasks/create/` | `GET`, `POST` | Formulário para criar uma nova tarefa |
| `/tasks/edit/<int:id>` | `GET`, `POST` | Formulário para editar uma tarefa existente |
| `/tasks/delete/<int:id>` | `GET`, `DELETE` | Página de confirmação e exclusão de tarefa |
| `/admin/` | `GET`, `POST` | Painel administrativo padrão do Django |

---

## Estrutura do projeto

```text
TaskManager/
├── config/          # Configurações principais e rotas globais
├── tasks/           # App de tarefas (models, views, forms, urls)
├── templates/       # Templates HTML (base, index, listagem, criação, edição e exclusão)
├── db.sqlite3       # Banco de dados SQLite
└── manage.py        # Utilitário de linha de comando do Django
```

---

## Como rodar o projeto

### 1. Pré-requisitos

- **Python 3** instalado na máquina.

### 2. Ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**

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

Após iniciar o servidor, acesse:

- **Página inicial:** `http://127.0.0.1:8000/`
- **Lista de tarefas:** `http://127.0.0.1:8000/tasks/`
