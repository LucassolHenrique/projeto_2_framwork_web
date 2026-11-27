# 🚀 ProfitPulse - Planejamento & Requisitos (Rumo ao Conceito A)

Este repositório contém a aplicação **ProfitPulse**, um painel administrativo e de controle de estoque/vendas para e-commerce. A aplicação está sendo desenvolvida com o objetivo de alcançar a nota máxima (**Conceito A**) combinando o desenvolvimento robusto do Trabalho 1 (Back-end) com a consolidação full-stack do Trabalho 2.

---

## 🌐 Links da Aplicação em Produção (Deploy Real)

*   **Frontend (Interface do Usuário):** [https://projeto-2-framwork-web.vercel.app](https://projeto-2-framwork-web.vercel.app)
*   **Backend (API Rest):** [https://profitpulse-backend-7rpg.onrender.com](https://profitpulse-backend-7rpg.onrender.com)

---

## 📋 1. Enunciados Oficiais dos Trabalhos

### 🔹 Trabalho 1: Desenvolvimento da API Back-end (REST)
> **Descrição Geral:**
> Este trabalho consiste no desenvolvimento de uma aplicação backend, aplicando boas práticas e princípios de arquitetura de software e de frameworks, e justificando adequadamente as decisões de design e de tecnologias utilizadas. O tema é livre, necessitando de persistência em banco de dados e escopo adequado.
>
> **Critérios de Avaliação:**
> * **Conceito C:** Esboço funcional com persistência, dois CRUDs adequados com arquitetura OK, uso do Git/GitHub e modelagem de domínios apropriada.
> * **Conceito B:** CRUDs + funcionalidades de negócio, validações, arquitetura em camadas e segurança aplicada corretamente (JWT).
> * **Conceito A:** Funcionalidade diferenciada (ex: Cache Redis, GraphQL), tratamento de erros global, validações, regras de negócio e exceções na aplicação, além de documentação e apresentação excelentes.

### 🔹 Trabalho 2: Aplicação Full-stack Completa
> **Descrição Geral:**
> Desenvolvimento da aplicação final (full-stack), aplicando boas práticas de arquitetura e frameworks. O escopo deve incluir funcionalidades de negócio, banco de dados e um modelo de renderização adequado (SPA). É obrigatório implementar soluções específicas de segurança e performance e complementar o relatório e apresentação anteriores.
>
> **Critérios de Avaliação:**
> * **Conceito C:** Aplicação full-stack funcional (mínimo 2 CRUDs), pelo menos **3 soluções de segurança** e **1 de performance** implementadas corretamente, Git/GitHub e documentação/apresentação OK.
> * **Conceito B:** Aplicação full-stack robusta com validações completas, modelo de renderização adequado (SPA), pelo menos **5 soluções de segurança** e **2 de performance** implementadas corretamente, além de documentação clara.
> * **Conceito A:** Realizar as tarefas do conceito B + **Deploy real** (frontend e backend), tratamento de erros/validações globais, regras de negócio refinadas e documentação/apresentação realizadas com excelência.

---

## 📊 2. Diagnóstico Atual (O que temos vs. O que falta)

### ✅ O que está pronto no código:
1. **CRUDs Funcionais:** Clientes/Usuários, Categorias e Produtos persistidos no SQLite via TypeORM.
2. **Modelo de Renderização:** SPA desenvolvido com React (Vite + TS) e integrado à API Express.
3. **Segurança (4 soluções):**
   * Autenticação via JWT no back-end em [authenticateToken.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/middleware/authenticateToken.ts).
   * Controle de Acesso Baseado em Cargos (RBAC) em [authorizeRole.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/middleware/authorizeRole.ts) e condicional no front-end.
   * Hashing de Senhas com `bcryptjs` em [AuthService.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/service/AuthService.ts).
   * Proteção contra SQL Injection automática via consultas parametrizadas do TypeORM.
4. **Performance (1 solução):**
   * Buscas paralelas usando `Promise.all` em [Dashboard.tsx](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/frontend/src/pages/Dashboard.tsx) e [Produtos.tsx](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/frontend/src/pages/Produtos.tsx).

---

### 🏆 O que foi implementado para garantir o **Conceito A**:

#### 🔒 Segurança (7 soluções implementadas):
- [x] **Middleware Helmet:** Configurar cabeçalhos HTTP de segurança para mitigar vulnerabilidades comuns (XSS, Clickjacking, MIME sniffing).
- [x] **Rate Limiting:** Limitar requisições de uma mesma origem para evitar ataques de força bruta ou DDoS.
- [x] **CORS Restrito:** Substituir a política wildcard (`*`) em [app.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/app.ts) por restrições adequadas do domínio do front-end.

#### ⚡ Performance (3 soluções implementadas):
- [x] **Database Indexes:** Otimizar buscas e ordenações por banco de dados adicionando índices nas colunas `categoriaId` e `email` dos modelos [Produto.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/model/Produto.ts) e `Usuario.ts`.
- [x] **Debounce Filter:** Implementar um hook de debounce no filtro textual do front-end para evitar renderizações excessivas e desnecessárias na listagem.

#### 🛡️ Robustez & Infraestrutura:
- [x] **Middleware Global de Erros:** Unificar o tratamento de exceções no back-end com um capturador centralizado para evitar vazamento de dados internos de banco de dados.
- [x] **Configuração de Deploy:** Adicionar arquivos de configuração (`render.yaml` e `vercel.json`) e um guia detalhado sobre como implantar o back-end e o front-end na nuvem.

#### 📚 Entregas da Disciplina:
- [x] **Relatório Escrito (PDF/DOC):** Relatório consolidando as decisões de arquitetura, segurança, performance e modelo de renderização (SPA).
- [x] **Slides da Apresentação:** Material para o pitch de 10 a 12 minutos destacando as soluções de performance e segurança.

---

## 🛠️ 3. Como Executar o Projeto Localmente

### 💻 3.1. Executando o Back-end (Express)
1. Acesse o diretório `backend`:
   ```bash
   cd backend
   ```
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Execute o seed para popular o banco de dados inicial:
   ```bash
   npm run seed
   ```
4. Inicie o servidor de desenvolvimento:
   ```bash
   npm run dev
   ```
O servidor estará rodando em `http://localhost:3000`.

### 🖥️ 3.2. Executando o Front-end (React + Vite)
1. Acesse o diretório `frontend`:
   ```bash
   cd frontend
   ```
2. Instale as dependências:
   ```bash
   npm install
   ```
3. Inicie o servidor de desenvolvimento:
   ```bash
   npm run dev
   ```
O frontend estará acessível em `http://localhost:5173`.

---

## 🔑 4. Credenciais de Teste para Login

Para testar a aplicação localmente ou em produção, utilize as seguintes credenciais cadastradas:

*   **Administrador:**
    *   **E-mail:** `admin@example.com`
    *   **Senha:** `senha123`
    *   **Cargo:** Admin (Acesso e edições totais)
*   **Operador:**
    *   **E-mail:** `operador@example.com`
    *   **Senha:** `senha456`
    *   **Cargo:** Operador (Cadastro e reajustes rápidos de produtos/categorias)
*   **Visualizador:**
    *   **E-mail:** `visualizador@example.com`
    *   **Senha:** `senha789`
    *   **Cargo:** Visualizador (Apenas leitura de tabelas e relatórios)

