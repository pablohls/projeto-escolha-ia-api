# 🌾 Escolha iA API

API REST para predição de risco agrícola usando Machine Learning.

## 🚀 Quick Start

### Opção 1: Makefile (Recomendado)

```bash
# Desenvolvimento
make dev

# Produção
make prod

# Ver todos os comandos
make help
```

### Opção 2: Script de Deploy

```bash
# Desenvolvimento
./deploy.sh dev start

# Produção
./deploy.sh prod start

# Ver ajuda
./deploy.sh
```

### Opção 3: Docker Compose Direto

```bash
# Desenvolvimento
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up

# Produção
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Opção 4: Local (sem Docker)

```bash
# Instalar dependências
poetry install

# Rodar aplicação
poetry run uvicorn backend.main:api --reload
```

## 📡 Endpoints

- **Health Check**: http://localhost:8000/health
- **Predição**: http://localhost:8000/api/v1/predict
- **Documentação**: http://localhost:8000/docs

## 📚 Documentação Completa

Toda a documentação está em **[docs/README.md](./docs/README.md)**:

- 📋 [Visão Geral do Projeto](./docs/PROJECT_OVERVIEW.md)
- 🔄 [Fluxogramas e Diagramas](./docs/FLOWCHARTS.md)
- 🤖 [Guia para LLMs](./docs/LLM_CONTEXT_GUIDE.md)
- 📖 [Referência da API](./docs/API_REFERENCE.md)
- 🏗️ [Arquitetura](./docs/ARCHITECTURE.md)
- ⚡ [Cheat Sheet](./docs/CHEAT_SHEET.md)
- 🎓 [Guia de Onboarding](./docs/ONBOARDING.md)
- 🐳 [Guia de Deploy Docker](./docs/DOCKER_DEPLOY_GUIDE.md)

## 🐳 Estrutura Docker

```
docker-compose.yml           # Configuração base
docker-compose.dev.yml       # Desenvolvimento (hot reload)
docker-compose.prod.yml      # Produção (AWS EC2)
```

**Leia mais**: [Guia de Deploy Docker](./docs/DOCKER_DEPLOY_GUIDE.md)

## 🛠️ Tecnologias

- **Python 3.10+**
- **FastAPI** - Framework web
- **Pydantic** - Validação de dados
- **scikit-learn 1.6.1** - Machine Learning
- **Docker** - Containerização
- **Poetry** - Gerenciamento de dependências

## 🔍 Endpoints da API

### Predição
- `POST /api/v1/predict` - Fazer predição de risco

### Informações do Modelo
- `GET /api/v1/model/info` - Informações detalhadas do modelo (features, pipeline, categorias)
- `GET /api/v1/model/categories/{field_name}` - Valores válidos para um campo específico
- `GET /api/v1/model/version` - Versões das bibliotecas utilizadas

### Health Check
- `GET /health` - Verificar status da API

**Documentação Interativa**: http://localhost:8000/docs

## 📊 Exemplo de Uso

### Fazer uma Predição

```bash
curl -X POST "http://localhost:8000/api/v1/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "Cod_Cultura": 12010900000011,
    "Cod_Ciclo": 20,
    "Cod_Solo": 3,
    "Cod_Munic": 50,
    "Cod_Meso": 1,
    "Cod_Micro": 1,
    "dec_number": 15,
    "SafraIni": 2024
  }'
```

**Resposta**:
```json
{
  "nivel_risco": "baixo",
  "classe_risco": 1
}
```

### Obter Informações do Modelo

```bash
# Ver informações gerais do modelo
curl "http://localhost:8000/api/v1/model/info"

# Ver valores válidos para um campo específico
curl "http://localhost:8000/api/v1/model/categories/Cod_Ciclo"

# Ver versões das bibliotecas
curl "http://localhost:8000/api/v1/model/version"
```

## 🎯 Comandos Úteis

```bash
# Desenvolvimento
make dev              # Iniciar
make logs-dev         # Ver logs
make shell            # Acessar shell

# Produção
make prod             # Iniciar
make logs-prod        # Ver logs
make rebuild-prod     # Rebuild completo

# Utilitários
make down             # Parar containers
make clean            # Limpar tudo
make status           # Ver status
```

## 📁 Estrutura do Projeto

```
.
├── backend/                 # Código da aplicação
│   ├── api/                # Endpoints (Controllers)
│   ├── domain/             # Lógica de negócio
│   ├── core/               # Configurações
│   └── infrastructure/     # Detalhes de implementação
├── ml_models/              # Modelos de ML
├── docs/                   # Documentação completa
├── docker-compose*.yml     # Configurações Docker
├── Dockerfile              # Imagem Docker
├── Makefile                # Comandos facilitados
├── deploy.sh               # Script de deploy
└── pyproject.toml          # Dependências
```

## 🔧 Configuração

### Variáveis de Ambiente

Crie um arquivo `.env` (opcional):

```bash
PROJECT_NAME="Escolha iA API"
VERSION="0.1.0"
# Adicione outras variáveis conforme necessário
```

### Configurações

Edite `backend/core/config.py` para ajustar configurações.

## 🚀 Deploy na AWS EC2

```bash
# 1. SSH na EC2
ssh -i sua-chave.pem ec2-user@seu-ip

# 2. Clonar repositório
git clone <seu-repositorio>
cd vertere-api

# 3. Deploy
make build-prod
make prod

# 4. Verificar
curl http://localhost:8000/health
```

**Leia mais**: [Guia de Deploy Docker](./docs/DOCKER_DEPLOY_GUIDE.md)

## 🧪 Testes

```bash
# Rodar testes (quando implementado)
make test
# ou
poetry run pytest
```

## 📞 Suporte

- **Arthur Steckelberg**: https://www.linkedin.com/in/arthur-steckelberg/
- **Illana de Miranda**: 
- **Marcelo walczak**: www.linkedin.com/in/marcelo-walczak-7165b145
- **Pablo Lemes**: https://www.linkedin.com/in/pablo-henrique-47022b57/

- **Documentação**: [docs/README.md](./docs/README.md)

**Para novos desenvolvedores**: Comece lendo o [Guia de Onboarding](./docs/ONBOARDING.md)

**Para LLMs**: Use o [Guia de Contexto para LLMs](./docs/LLM_CONTEXT_GUIDE.md)
# projeto-escolha-ia-api
