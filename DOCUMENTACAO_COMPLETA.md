# 📚 Documentação Geral do Projeto: ProfitPulse

## 1. O que é o projeto e para que serve?
O **ProfitPulse** é um painel administrativo completo de e-commerce e inventário full-stack. Ele resolve a falta de controle operacional, riscos de segurança e ineficiência de processos em pequenos e-commerces. 

### Principais Casos de Uso:
*   **Gestão de Estoque Crítico:** Visualização centralizada de alertas para itens abaixo de 5 unidades.
*   **Reajuste de Preços em Lote:** Capacidade de aumentar ou diminuir preços de todos os produtos de uma categoria de uma só vez (regra de negócio diferenciada).
*   **Ajuste Rápido de Inventário:** Incrementos e decrementos imediatos diretamente na tabela de produtos, com validação nativa.
*   **RBAC (Controle Baseado em Cargos):** Diferenciação de acessos entre `admin` (acesso total), `operador` (cadastros e reajustes) e `visualizador` (apenas consulta).

---

## 2. Tecnologias Utilizadas e Arquitetura
*   **Back-end:** Node.js com Express e TypeScript, utilizando TypeORM para persistência de dados em banco SQLite.
*   **Front-end:** Single Page Application (SPA) reativa desenvolvida com React (Vite + TypeScript) e integrada ao back-end via Axios.
*   **Estilização:** CSS customizado (design moderno com suporte a temas harmônicos, layouts responsivos e efeitos de hover).

---

## 3. Estratégias de Segurança (7 Soluções)
1.  **Autenticação JWT:** Geração de tokens de acesso stateless com expiração de 24 horas.
2.  **Controle de Acesso Baseado em Cargos (RBAC):** Middleware impedindo que operadores sem privilégios alterem dados no back-end.
3.  **Hashing de Senhas (bcryptjs):** Armazenamento seguro de senhas com salting ativo.
4.  **Prepared Statements (TypeORM):** Proteção contra ataques de SQL Injection em todas as rotas.
5.  **HTTP Security Headers (Helmet):** Proteção contra vulnerabilidades XSS, Clickjacking e MIME sniffing.
6.  **Rate Limiting:** Restrição de abusos (máximo de 100 requisições por IP a cada 15 minutos nas rotas de autenticação).
7.  **CORS Restrito:** Liberação explícita apenas do domínio oficial do front-end em produção.

---

## 4. Estratégias de Performance (3 Soluções)
1.  **Promise.all (Paralelização):** O front-end dispara as requisições de Produtos e Categorias concorrentemente, reduzindo o tempo de carregamento de dados em 50%.
2.  **Database Indexes (Índices):** Uso do decorator `@Index` em `email` (Usuario) e `categoriaId` (Produto) para acelerar a busca no banco de dados SQLite.
3.  **Debounce na Pesquisa Textual:** Filtro de busca do React configurado com atraso (timeout) de 300ms, evitando re-renderizações excessivas e buscas redundantes enquanto o usuário digita.

---

## 5. Como a Inteligência Artificial foi Utilizada
A Inteligência Artificial (IA) desempenhou um papel analítico e de auxílio de engenharia durante o desenvolvimento do ProfitPulse, com as seguintes atuações principais:
1.  **Detalhamento e Refinamento de Código:** Criação e especificação fina de middlewares de segurança (como o customizado de RBAC e tratamento global de erros) e adequação de decorators do TypeORM.
2.  **Integração e Conexões (Full-stack):** Planejamento da comunicação assíncrona entre o front-end e o back-end (interceptores do Axios para JWT, gerenciamento de estados globais de autenticação e rotas protegidas no React Router).
3.  **Desenvolvimento do Front-end e UI/UX:** Estruturação da SPA utilizando React e TypeScript, bem como assistência na criação de componentes responsivos, hooks utilitários de estado (como o Hook de Debounce) e layouts CSS modernos com micro-interações.
