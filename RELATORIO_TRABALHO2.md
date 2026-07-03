# 📊 Relatório Técnico: Projeto ProfitPulse
## Sistema de Gestão de Vendas, Catálogo e Inventário (Full-stack)

**Autores:** Henrique & Lucas Sol  
**Disciplina:** Desenvolvimento de Frameworks Web / Engenharia de Software  
**Conceito Alvo:** A ⭐

---

## 1. Introdução
Este relatório documenta o desenvolvimento da aplicação **ProfitPulse**, um sistema web completo (full-stack) projetado para otimizar e controlar a gestão interna de catálogo, estoque de produtos, divisões por categorias e controle de acesso a usuários. O projeto foi concebido para atender às exigências das etapas 1 e 2 da disciplina, aplicando as melhores práticas de arquitetura de software, padrões de frameworks, segurança defensiva, e otimização de performance no fluxo de rede e banco de dados.

---

## 2. O Problema
No ecossistema de micro e pequenas empresas de comércio e e-commerce, a inconsistência de inventário e a falta de centralização operacional geram perdas de receita significativas. Os problemas mais comuns incluem:
*   **Falta de controle de estoque:** Rupturas (estoque zerado) e vendas sem itens físicos disponíveis.
*   **Ineficiência Operacional:** Necessidade de reajustar preços de dezenas de itens individualmente em datas sazonais.
*   **Falta de Auditoria e Controle:** Colaboradores sem atribuição clara de funções, facilitando erros humanos e acessos não autorizados a dados confidenciais de faturamento e administração.
*   **Lentidão no Acesso:** Interfaces corporativas lentas que sobrecarregam servidores com requisições repetitivas.

---

## 3. A Solução
A aplicação **ProfitPulse** resolve esses gargalos unificando o controle de produtos e categorias em uma Single Page Application (SPA) responsiva integrada a uma API REST robusta.

### Funcionalidades de Negócio Implementadas:
1.  **CRUDs Integrados:** Gestão completa de Usuários (com controle de permissões), Categorias (com agrupamentos lógicos de mercado) e Produtos.
2.  **Ajuste de Preços em Lote:** Módulo avançado no dashboard que permite reajustar (aumentar ou dar desconto percentual) em todos os produtos de uma categoria com um único clique.
3.  **Controle de Estoque Crítico:** Sistema de monitoramento visual no dashboard que alerta os administradores sobre produtos com nível de estoque abaixo de 5 unidades.
4.  **Ajuste Rápido de Inventário:** Controles em linha na tabela que permitem incrementar ou decrementar o estoque unitário de forma rápida com validações de consistência (estoque não pode ficar negativo).

---

## 4. Soluções de Segurança Implementadas (Total: 7 Soluções)

Para atender e superar as diretrizes do **Conceito A**, implementamos sete camadas de segurança lógica e defensiva na API e no Front-end:

1.  **Autenticação Stateless (JWT):** As requisições para rotas protegidas são validadas através de tokens JSON Web Tokens (JWT) gerados sob chaves criptográficas fortes, com expiração automática de 24 horas.
2.  **Controle de Acesso Baseado em Cargos (RBAC):** Os usuários possuem cargos específicos (`admin`, `operador`, `visualizador`). Rotas de escrita ou exclusão exigem autenticação do middleware [authorizeRole.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/middleware/authorizeRole.ts), impedindo escalabilidade de privilégios. No front-end, botões de ação são omitidos para o perfil `visualizador`.
3.  **Criptografia Criptográfica de Senhas (bcryptjs):** Armazenamento de senhas no banco de dados SQLite de forma irreversível utilizando hashes gerados com salting ativo de 10 rounds no cadastro.
4.  **Proteção contra SQL Injection (TypeORM Prepared Statements):** Todas as queries executadas no banco SQLite passam pelas camadas parametrizadas nativas do TypeORM, mitigando de forma total injeções maliciosas de SQL nos inputs.
5.  **Headers HTTP de Segurança (Helmet):** Middleware centralizado [helmet](https://helmetjs.github.io/) aplicado globalmente no Express. Configura cabeçalhos HTTP defensivos que previnem ataques de XSS (Cross-Site Scripting), Clickjacking, MIME-sniffing e força de transporte HTTPS (HSTS).
6.  **Proteção contra DDoS e Força Bruta (Rate Limiting):** Limitador de requisições configurado nas rotas de autenticação (`/api/auth`). Impede que um mesmo endereço IP realize mais de 100 requisições em uma janela de 15 minutos.
7.  **Política Restrita de CORS (Cross-Origin Resource Sharing):** No código de produção, o wildcard genérico `*` foi removido, permitindo a comunicação com a API exclusivamente por origens autorizadas (como a URL pública da SPA React na Vercel).

---

## 5. Soluções de Performance Implementadas (Total: 3 Soluções)

Implementamos três estratégias técnicas para maximizar o desempenho e a velocidade de resposta do sistema:

1.  **Buscas Paralelas Concorrentes (`Promise.all`):** No front-end React, as requisições iniciais das páginas de [Dashboard.tsx](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/frontend/src/pages/Dashboard.tsx) e [Produtos.tsx](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/frontend/src/pages/Produtos.tsx) são disparadas de forma paralela via JavaScript, reduzindo pela metade o tempo de carregamento da interface.
2.  **Índices no Banco de Dados (Database Indexing):** Configuração explícita do decorator `@Index` em colunas altamente requisitadas e filtradas nas tabelas de dados, como `categoriaId` em [Produto.ts](file:///c:/Users/Lucas%20Sol/Documents/GitHub/Trabalho_fullstack_2/backend/src/model/Produto.ts) e `email` em `Usuario.ts`. Isso acelera significativamente as junções (`joins`) e buscas textuais à medida que o volume de registros cresce.
3.  **Debounce na Pesquisa Textual (Front-end):** Mecanismo de debounce de 300ms implementado na barra de buscas da listagem de produtos. Isso previne que a tabela de produtos realize filtragens complexas na memória a cada caractere digitado, aguardando que o usuário conclua a digitação.

---

## 6. Arquitetura do Sistema e Modelo de Renderização

### 🏗️ Arquitetura em Camadas
O back-end do ProfitPulse foi arquitetado em camadas isoladas com base nos princípios SOLID:
*   **Model Layer (Entidades):** Define a modelagem de domínio e persistência dos dados (TypeORM).
*   **Repository Layer:** Responsável pelas operações de leitura e gravação física de registros no banco SQLite.
*   **Service Layer (Casos de Uso):** Contém a lógica e as regras de negócio puras (ex: regras de reajuste de preço em lote, consistência de estoque).
*   **Controller Layer:** Trata a recepção das requisições HTTP, valida tipos de dados básicos e responde ao cliente.
*   **Middlewares:** Camadas de segurança e tratamento global de erros interceptando o fluxo antes e depois de atingir os controllers.

### 🌐 Modelo de Renderização: Single Page Application (SPA)
Adotamos o modelo de renderização do lado do cliente (Client-Side Rendering - CSR) com **React e Vite**.
*   **Funcionamento:** O navegador realiza a requisição inicial e recebe um bundle HTML/JS vazio. O React assume o controle, renderiza os componentes na tela de forma dinâmica e consome dados da API via chamadas assíncronas (Axios).
*   **Justificativa:** Proporciona uma experiência fluida para sistemas administrativos, evitando recarregamentos completos de tela e melhorando a velocidade percebida pelo usuário final (sensação de aplicativo desktop nativo).

---

## 7. Ferramentas Utilizadas
*   **Express (Node.js):** Framework ágil para criação de APIs REST.
*   **TypeORM:** Object-Relational Mapper (ORM) robusto para gerenciar conexões SQL de forma segura e orientada a objetos.
*   **SQLite:** Banco de dados relacional leve e sem servidor, ideal para desenvolvimento ágil e demonstrações locais consistentes.
*   **React (Vite + TypeScript):** Framework e utilitários modernos para construção do ecossistema front-end SPA performático.
*   **IAs Generativas (ChatGPT/Gemini):** Utilizadas de forma crítica e analítica para geração de código boilerplate inicial (controllers, configurações de empacotamento TS) e refinamento de estilização visual em CSS.

---

## 8. Considerações Finais
O desenvolvimento do ProfitPulse demonstra como a aplicação de boas práticas arquiteturais, padrões de segurança ativos (Helmet, Rate Limiter, CORS restrito) e otimizações de rede/banco de dados (Promise.all, índices e debounce) elevam uma aplicação comercial padrão ao nível corporativo de excelência. A separação clara de responsabilidades entre front e back facilita manutenções e evoluções futuras.
