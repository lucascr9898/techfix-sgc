# 🔧 TechFix SGC
### Sistema de Gestão Comercial para Assistência Técnica

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Django](https://img.shields.io/badge/Django-4.2-green) ![DRF](https://img.shields.io/badge/DRF-3.14-red) ![JWT](https://img.shields.io/badge/JWT-Auth-orange)

---

## 📋 Sobre o Projeto

O **TechFix SGC** é um sistema web completo para gestão comercial de assistências técnicas. Permite gerenciar clientes, produtos/estoque, registrar vendas e gerar relatórios com gráficos.

**Desenvolvido com:** Django 4.2 + Django REST Framework + JWT Authentication

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.10 ou superior
- pip

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/SEU_USUARIO/techfix-sgc.git
cd techfix-sgc

# 2. Crie e ative o ambiente virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute o setup (cria banco + usuários iniciais)
python setup.py

# 5. Inicie o servidor
python manage.py runserver
```

### Acesse o sistema
- **Sistema:** http://127.0.0.1:8000/
- **Admin Django:** http://127.0.0.1:8000/admin/

### Usuários padrão
| Usuário | Senha | Perfil |
|---------|-------|--------|
| admin | admin123 | ADMIN |
| funcionario | func123 | FUNCIONÁRIO |

---

## 🏗️ Arquitetura

```
techfix/
├── apps/
│   ├── usuarios/      # Autenticação e controle de acesso
│   ├── clientes/      # Gestão de clientes
│   ├── produtos/      # Gestão de produtos e estoque
│   ├── vendas/        # Registro de vendas
│   └── relatorios/    # Relatórios e gráficos
├── templates/         # Templates HTML (Django + Bootstrap)
├── static/            # CSS, JS, imagens
├── techfix/           # Configurações do projeto
├── manage.py
├── setup.py           # Script de instalação
├── requirements.txt
└── banco_de_dados.sql # Script SQL
```

**Padrão arquitetural:** MVT (Model-View-Template) com API REST em camadas separadas.

---

## 🔌 API REST

Todas as rotas retornam JSON. Autenticação via JWT Bearer Token.

### Autenticação
```
POST /api/auth/login/
Body: { "username": "admin", "password": "admin123" }
Retorna: { "access": "token...", "refresh": "...", "perfil": "ADMIN" }
```

### Endpoints
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | `/api/auth/login/` | Login (retorna JWT) |
| GET | `/api/clientes/` | Listar clientes |
| POST | `/api/clientes/` | Criar cliente |
| GET | `/api/clientes/{id}/` | Detalhe cliente |
| PUT | `/api/clientes/{id}/` | Editar cliente |
| DELETE | `/api/clientes/{id}/` | Excluir cliente |
| GET | `/api/produtos/` | Listar produtos |
| POST | `/api/produtos/` | Criar produto |
| GET | `/api/vendas/` | Listar vendas |
| POST | `/api/vendas/criar/` | Criar venda |
| GET | `/api/vendas/{id}/` | Detalhe venda |

### Exemplo de uso
```bash
# Login
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Listar clientes (com token)
curl http://127.0.0.1:8000/api/clientes/ \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

---

## 🗃️ Banco de Dados

**Tabelas:** `usuarios`, `clientes`, `produtos`, `vendas`, `itens_venda`

O banco SQLite é criado automaticamente pelo `setup.py`. O script `banco_de_dados.sql` contém o schema completo para outros SGBDs.

---

## 👥 Equipe

| Nome | Função |
|------|--------|
| [Nome 1] | Backend / Models |
| [Nome 2] | Frontend / Templates |
| [Nome 3] | API REST / JWT |
| [Nome 4] | Banco de Dados / Docs |

---

## 📚 Tecnologias

- **Backend:** Python 3.10, Django 4.2
- **API:** Django REST Framework 3.14
- **Auth:** SimpleJWT
- **Banco:** SQLite (dev) / PostgreSQL (prod)
- **Frontend:** HTML5, CSS3, Chart.js, Font Awesome
- **Versionamento:** Git + GitHub
