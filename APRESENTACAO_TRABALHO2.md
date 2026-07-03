# ⚙️ ProfitPulse
## Dashboard Admin de E-commerce & Inventário Full-Stack

### Apresentação Técnica | 10-12 minutos
**Autores:** Henrique & Lucas Sol  
**Conceito Alvo:** A ⭐

---

## SLIDE 1: CAPA
**ProfitPulse**
*   Sistema Full-stack de Catálogo, Estoque e Gestão de Vendas.
*   **Arquitetura:** Camadas (Backend) + SPA (React / Vite).
*   **Foco Principal:** Soluções de Segurança, Otimização de Performance e Deploy.

---

## SLIDE 2: O PROBLEMA & A SOLUÇÃO
### Desafios de Pequenos E-commerces:
*   Falta de controle de estoque crítico.
*   Ineficiência na alteração de preços (ações manuais repetitivas).
*   Riscos de vazamento de dados e falta de regras de cargo claras.

### A Solução ProfitPulse:
*   Painel unificado com controle de estoque visual e alertas automáticos.
*   Lógica de Negócio diferenciada: **Reajuste de Preços em Lote** por Categoria.
*   Controles rápidos em linha para ajuste imediato de inventário.

---

## SLIDE 3: MODELO DE RENDERIZAÇÃO (SPA)
### Single Page Application (SPA) com React
*   **Renderização no Cliente (CSR):** O navegador carrega o bundle inicial e monta a interface dinamicamente via JavaScript.
*   **Comunicação Assíncrona:** Dados trafegam exclusivamente via JSON consumido da API Express com Axios.
*   **Vantagens de UX:** Navegação instantânea entre telas (Dashboard, Produtos, Categorias, Usuários) sem recarregamentos completos de página.

---

## SLIDE 4: SOLUÇÕES DE SEGURANÇA (1 a 4)
*   **1. Autenticação Stateless (JWT):** Login gera tokens JWT assinados com expiração de 24 horas.
*   **2. Controle de Acesso Baseado em Cargos (RBAC):** Níveis de permissão (`admin`, `operador`, `visualizador`). Operações de alteração são bloqueadas no backend para `visualizador`.
*   **3. Hashing de Senhas:** Cadastro com hash seguro gerado pela biblioteca `bcryptjs`.
*   **4. Proteção contra SQL Injection:** Consultas parametrizadas executadas automaticamente pelo TypeORM.

---

## SLIDE 5: SOLUÇÕES DE SEGURANÇA AVANÇADAS (5 a 7)
*   **5. Helmet HTTP Headers:** Configuração de 15+ cabeçalhos de segurança (contra XSS, MIME sniffing e Clickjacking).
*   **6. Rate Limiting:** Bloqueio automático de IP após 100 requisições em 15 minutos na rota de autenticação (evita força bruta).
*   **7. CORS Restrito:** Configuração direcionada no Express para aceitar requisições apenas da URL do frontend React em produção.

---

## SLIDE 6: SOLUÇÕES DE PERFORMANCE
*   **1. Promise.all (Buscas Paralelas):** O frontend dispara requisições de Produtos e Categorias em concorrência, reduzindo o tempo de carregamento inicial em 50%.
*   **2. Índices de Banco de Dados:** Adicionados decorators `@Index` nas colunas de busca frequente (`categoriaId` e `email`), acelerando as consultas do SQLite.
*   **3. Debounce na Busca do Frontend:** Acelerador de performance de renderização no React. Evita que buscas parciais re-renderizem a tabela a cada clique do teclado.

---

## SLIDE 7: TRATAMENTO DE ERROS GLOBAL (CONCEITO A)
### Tratamento Centralizado no Backend
*   **errorHandler Middleware:** Registrado como interceptador de saída no Express.
*   **Mapeamento de Erros:** Identifica erros do banco de dados (ex: restrições do SQLite) e responde com códigos de status HTTP sem vazar informações internas de infraestrutura.

---

## SLIDE 8: DEPLOY REALIZADO
*   **Back-end:** Deploy automatizado na nuvem usando **Render** (via configuração [render.yaml](./render.yaml)).
*   **Front-end:** Hospedagem otimizada de SPA no **Vercel**.
*   **Link de Demonstração:** [Inserir Link do Github]

---

## SLIDE 9: DEMONSTRAÇÃO DO SISTEMA
### Roteiro de Demonstração Ao Vivo (3 minutos):
1.  **Login com Usuários Diferentes:**
    *   Entrar como `visualizador` (mostra que ações de CRUD e Reajuste em Lote estão desabilitadas).
    *   Entrar como `admin` (acesso total liberado).
2.  **Executar Reajuste de Preços em Lote:** Aplicar reajuste em uma categoria e ver preços mudando no Dashboard e na tabela.
3.  **Simular Erro / Validação:** Tentar salvar produto com preço negativo ou nome vazio (mostra tratamento do middleware global).
