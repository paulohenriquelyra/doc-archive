# Doc Archive - Frontend

Interface moderna e responsiva para o gerenciador de documentos PDF, desenvolvida em React com Tailwind CSS e shadcn/ui.

## Funcionalidades

- **Interface Moderna**: Design responsivo com animações suaves e micro-interações
- **Upload de Documentos**: Interface intuitiva para envio de PDFs com metadados
- **Busca Avançada**: Sistema de busca em tempo real por título, autor, tags ou descrição
- **Visualização**: Preview e download de documentos diretamente na interface
- **Gerenciamento**: Listagem, edição e exclusão de documentos
- **Responsivo**: Funciona perfeitamente em desktop, tablet e mobile

## Tecnologias Utilizadas

- **React 18**: Framework principal
- **Vite**: Build tool e dev server
- **Tailwind CSS**: Framework de estilos utilitários
- **shadcn/ui**: Componentes de UI modernos e acessíveis
- **Lucide Icons**: Ícones SVG otimizados
- **Framer Motion**: Animações e transições suaves
- **pnpm**: Gerenciador de pacotes

## Desenvolvimento Local

### Pré-requisitos
- Node.js 18+
- pnpm

### Instalação
```bash
cd frontend
pnpm install
```

### Execução
```bash
pnpm run dev
```

A aplicação estará disponível em `http://localhost:5173`

### Build para Produção
```bash
pnpm run build
```

## Estrutura do Projeto

```
src/
├── components/
│   └── ui/          # Componentes shadcn/ui
├── assets/          # Imagens e recursos estáticos
├── hooks/           # Custom hooks React
├── lib/             # Utilitários e configurações
├── App.jsx          # Componente principal
├── App.css          # Estilos globais
├── index.css        # Estilos base
└── main.jsx         # Entry point
```

## Componentes Principais

### App.jsx
Componente principal que gerencia:
- Estado global da aplicação
- Comunicação com a API
- Roteamento e navegação
- Gerenciamento de uploads

### Funcionalidades da Interface

#### Upload de Documentos
- Drag & drop para arquivos PDF
- Formulário com metadados (título, autor, descrição, tags)
- Validação de tipos de arquivo
- Feedback visual durante upload

#### Lista de Documentos
- Cards responsivos com informações do documento
- Ações rápidas (visualizar, baixar, excluir)
- Animações de entrada e saída
- Paginação automática

#### Sistema de Busca
- Busca em tempo real
- Filtros por múltiplos campos
- Resultados destacados
- Histórico de buscas

## Docker

### Build da Imagem
```bash
docker build -t doc-archive-frontend .
```

### Execução com Docker
```bash
docker run -p 80:80 doc-archive-frontend
```

## Configuração de Produção

### Nginx
A aplicação usa Nginx para:
- Servir arquivos estáticos
- Proxy reverso para API
- Compressão gzip
- Cache de assets
- Configurações de segurança

### Variáveis de Ambiente
- `NODE_ENV`: Define se está em desenvolvimento ou produção
- API_BASE_URL é automaticamente configurada baseada no ambiente

## Responsividade

A interface é totalmente responsiva com breakpoints:
- **Mobile**: < 640px
- **Tablet**: 640px - 1024px  
- **Desktop**: > 1024px

## Acessibilidade

- Componentes seguem padrões ARIA
- Navegação por teclado
- Contraste adequado
- Textos alternativos para imagens
- Foco visível em elementos interativos

## Performance

- Lazy loading de componentes
- Otimização de imagens
- Code splitting automático
- Cache de assets estáticos
- Compressão gzip
