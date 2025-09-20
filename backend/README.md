# Doc Archive - Backend API

Este é o backend da aplicação Doc Archive, uma API REST desenvolvida em Flask para gerenciar documentos PDF.

## Funcionalidades

- **Upload de PDFs**: Envio seguro de arquivos PDF com extração automática de metadados
- **Listagem**: Visualização de todos os documentos com informações detalhadas
- **Busca**: Sistema de busca por título, autor, tags ou descrição
- **Metadados**: Extração automática de informações como número de páginas e autor
- **Armazenamento**: Persistência em SQLite com arquivos em volume montado

## Endpoints da API

### Health Check
- `GET /api/health` - Verifica se a API está funcionando

### Documentos
- `GET /api/documents` - Lista todos os documentos
- `GET /api/documents/<id>` - Obtém detalhes de um documento específico
- `POST /api/documents` - Faz upload de um novo documento
- `DELETE /api/documents/<id>` - Remove um documento

### Arquivos
- `GET /api/files/<filename>` - Serve arquivos PDF para visualização/download

### Busca
- `GET /api/search?q=<termo>` - Busca documentos por termo

## Estrutura de Dados

Cada documento possui os seguintes campos:

```json
{
  "id": "uuid-único",
  "title": "Título do documento",
  "original_filename": "nome-original.pdf",
  "filename": "nome-seguro-no-servidor.pdf",
  "file_size": 1024000,
  "upload_date": "2024-01-01T12:00:00",
  "author": "Autor do documento",
  "description": "Descrição opcional",
  "tags": ["tag1", "tag2"],
  "page_count": 10
}
```

## Desenvolvimento Local

### Pré-requisitos
- Python 3.11+
- pip

### Instalação
```bash
cd backend
pip install -r requirements.txt
```

### Execução
```bash
python -m app
```

A API estará disponível em `http://localhost:5000`

### Testes
```bash
python test_api.py
```

## Docker

### Build da Imagem
```bash
docker build -t doc-archive-backend .
```

### Execução com Docker
```bash
docker run -p 5000:5000 -v $(pwd)/data:/data doc-archive-backend
```

## Configuração para Produção

A aplicação usa Gunicorn como servidor WSGI em produção. As configurações importantes:

- **Workers**: 2 processos
- **Timeout**: 120 segundos (para uploads grandes)
- **Bind**: 0.0.0.0:5000

## Volumes Persistentes

A aplicação requer dois diretórios persistentes:

- `/data/uploads/` - Armazenamento dos arquivos PDF
- `/data/database/` - Banco de dados SQLite

## Segurança

- Validação de tipos de arquivo (apenas PDF)
- Nomes de arquivo seguros (secure_filename)
- CORS configurado para desenvolvimento
- Validação de entrada em todos os endpoints
