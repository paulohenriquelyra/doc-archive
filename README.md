# Doc Archive - Gerenciador de Documentos PDF

Uma aplicação moderna e completa para gerenciar documentos PDF, desenvolvida com React e Flask, projetada para deploy em Kubernetes.

## 🚀 Funcionalidades

- **Upload Seguro**: Envio de arquivos PDF com validação e extração automática de metadados
- **Busca Avançada**: Sistema de busca por título, autor, tags ou descrição
- **Interface Moderna**: Design responsivo com animações suaves e micro-interações
- **Visualização**: Preview e download de documentos diretamente na interface
- **Gerenciamento Completo**: Listagem, edição e exclusão de documentos
- **API REST**: Backend robusto com endpoints bem documentados
- **Deploy Automatizado**: Pipeline CI/CD completo com GitHub Actions

## 🛠️ Arquitetura

A aplicação segue uma arquitetura de microserviços com separação clara entre frontend e backend:

### Frontend (React + Nginx)
- **Tecnologia**: React 18 com Vite
- **UI**: Tailwind CSS + shadcn/ui
- **Animações**: Framer Motion
- **Servidor**: Nginx para produção

### Backend (Flask + Gunicorn)
- **API**: Flask com endpoints RESTful
- **Banco de Dados**: SQLite para simplicidade
- **Servidor**: Gunicorn para produção
- **Processamento**: PyPDF2 para extração de metadados

### Infraestrutura
- **Orquestração**: Kubernetes
- **Storage**: Persistent Volume para dados
- **CI/CD**: GitHub Actions
- **Registry**: Docker Hub

## 📁 Estrutura do Projeto

```
/doc-archive
├── .github/workflows/
│   └── cicd.yaml                    # Pipeline de CI/CD
│
├── backend/
│   ├── app/
│   │   └── __init__.py             # API Flask principal
│   ├── requirements.txt            # Dependências Python
│   ├── Dockerfile                  # Container do backend
│   ├── test_api.py                 # Testes da API
│   └── README.md                   # Documentação do backend
│
├── frontend/
│   ├── src/
│   │   ├── components/             # Componentes React
│   │   ├── App.jsx                 # Componente principal
│   │   └── ...                     # Outros arquivos React
│   ├── Dockerfile                  # Container do frontend
│   ├── nginx.conf                  # Configuração do Nginx
│   └── README.md                   # Documentação do frontend
│
└── k8s/
    ├── persistent-volume-claim.yaml # Volume para dados
    ├── backend-deployment.yaml     # Deploy do backend
    ├── backend-service.yaml        # Serviço do backend
    ├── frontend-deployment.yaml    # Deploy do frontend
    └── frontend-service.yaml       # Serviço do frontend
```

## ⚙️ Configuração e Deploy

### Pré-requisitos

1. **Cluster Kubernetes** funcionando (RKE2, K3s, etc.)
2. **Self-hosted runner** do GitHub Actions configurado
3. **Docker Hub** account para registry de imagens
4. **kubectl** configurado no runner

### Secrets do GitHub

Configure os seguintes secrets no repositório:

| Secret                | Descrição                                                                 |
| --------------------- | ------------------------------------------------------------------------- |
| `DOCKER_HUB_USERNAME` | Seu nome de usuário do Docker Hub                                        |
| `DOCKER_HUB_TOKEN`    | Token de acesso do Docker Hub com permissões de leitura e escrita        |
| `KUBECONFIG`          | Conteúdo do arquivo `~/.kube/config` codificado em Base64                |

**Para gerar o KUBECONFIG em Base64:**
```bash
cat ~/.kube/config | base64 -w 0
```

### Deploy Automático

1. **Push para main**: Qualquer commit na branch `main` dispara o pipeline
2. **Build**: Constrói as imagens Docker do frontend e backend
3. **Push**: Envia as imagens para o Docker Hub
4. **Deploy**: Aplica os manifestos no cluster Kubernetes

### Acesso à Aplicação

Após o deploy, a aplicação estará disponível em:
- **URL**: `http://<IP_DO_SEU_CLUSTER>:30088`

## 🔧 Desenvolvimento Local

### Backend
```bash
cd backend
pip install -r requirements.txt
python -m app
# API disponível em http://localhost:5000
```

### Frontend
```bash
cd frontend
pnpm install
pnpm run dev
# Interface disponível em http://localhost:5173
```

### Testes
```bash
# Testar API do backend
cd backend
python test_api.py
```

## 📊 Endpoints da API

### Documentos
- `GET /api/documents` - Lista todos os documentos
- `GET /api/documents/<id>` - Obtém detalhes de um documento
- `POST /api/documents` - Faz upload de um novo documento
- `DELETE /api/documents/<id>` - Remove um documento

### Arquivos
- `GET /api/files/<filename>` - Serve arquivos PDF

### Busca
- `GET /api/search?q=<termo>` - Busca documentos

### Saúde
- `GET /api/health` - Verifica status da API

## 🔒 Segurança

- Validação de tipos de arquivo (apenas PDF)
- Nomes de arquivo seguros
- CORS configurado adequadamente
- Validação de entrada em todos os endpoints
- Headers de segurança no Nginx

## 📈 Monitoramento

- Health checks automáticos
- Logs estruturados
- Métricas de performance
- Alertas de falhas no pipeline

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

**Desenvolvido com ❤️ usando React, Flask e Kubernetes**
