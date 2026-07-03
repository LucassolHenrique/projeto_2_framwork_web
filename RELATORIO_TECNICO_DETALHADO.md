# 📊 RELATÓRIO TÉCNICO E DE ARQUITETURA DETALHADO — PROFITPULSE
**Disciplina:** Desenvolvimento de Frameworks Web / Engenharia de Software  
**Autores:** Henrique & Lucas Sol  
**Conceito Alvo:** A ⭐  

---

## 1. INTRODUÇÃO E ESCOPO DO SISTEMA

O **ProfitPulse** é um ecossistema de gestão administrativa (ERP) e controle de inventário para e-commerce. A aplicação foi concebida sob o modelo de desenvolvimento em camadas e arquitetura cliente-servidor (decoplada), garantindo manutenibilidade, extensibilidade e segurança de dados de ponta a ponta.

### 1.1. O Problema de Negócio Solucionado
Pequenos comércios eletrônicos sofrem com a falta de dados estruturados e a descentralização operacional. O controle manual de estoque gera atrasos na entrega e falhas no fluxo de caixa (venda de itens indisponíveis). Adicionalmente, ações sazonais (como Black Friday) exigem reajustes manuais exaustivos de preços de dezenas de itens. O ProfitPulse soluciona estes problemas oferecendo:
*   **Controle Visual de Estoque Crítico:** Sinalização visual com alertas automáticos baseados em regras de negócio (abaixo de 5 unidades).
*   **Gestão de Acesso Baseada em Cargos (RBAC):** Proteção contra falhas humanas e escalabilidade indevida de privilégios.
*   **Módulo de Reajuste em Lote:** Otimização de tempo por meio de reajustes percentuais instantâneos.

---

## 2. MODELAGEM DE DOMÍNIO E MODELO DE RENDERIZAÇÃO (SPA)

### 2.1. Modelagem de Dados e CRUDs (Trabalho 1 e 2)
Para estruturar o sistema de forma consistente, definimos três domínios principais inter-relacionados de forma física no banco de dados SQLite via ORM (TypeORM):
1.  **Categoria (Domain Category):** Agrupa os produtos logicamente. Possui uma relação de um-para-muitos (`One-to-Many`) com a entidade de Produtos.
2.  **Produto (Domain Product):** Contém os dados de inventário, preço, descrição e vínculo de categoria (chave estrangeira `categoriaId` indexada).
3.  **Usuario (Domain User):** Armazena as credenciais de segurança (`email`, `senha` criptografada) e a role associada (`admin`, `operador`, `visualizador`).

A modelagem garante integridade referencial: a exclusão de uma categoria contendo produtos é tratada pelo banco de dados ou interceptada na regra de negócio para evitar registros órfãos.

### 2.2. Modelo de Renderização SPA (Single Page Application)
A interface é construída como uma SPA em **React (Vite + TypeScript)** utilizando renderização do lado do cliente (Client-Side Rendering - CSR).
*   **Como funciona:** O navegador baixa um arquivo HTML básico e um bundle compactado contendo o código JavaScript compilado pelo Vite. O React intercepta a navegação local utilizando rotas em memória (React Router) e monta os componentes na tela de forma dinâmica, sem recarregar o navegador.
*   **Por que foi escolhido:** Sistemas administrativos necessitam de alta interatividade. A arquitetura SPA elimina as latências de renderização de páginas no servidor (SSR), trafegando exclusivamente dados brutos em formato JSON via chamadas assíncronas com o cliente Axios. Isso gera a sensação de um aplicativo desktop nativo e poupa largura de banda de rede.

---

## 3. ARQUITETURA EM CAMADAS (SOLID)

O backend Express adota um modelo de arquitetura modular baseado em camadas de responsabilidades isoladas:

```
[Cliente React] 
       │ (Requisição HTTP)
       ▼
[Camada de Roteamento / Middlewares] (Autenticação, RBAC, Validação de Tipos)
       │
       ▼
[Camada de Controllers] (Extração de parâmetros, validação de payload básico e retorno HTTP)
       │
       ▼
[Camada de Services] (Regras de negócio, cálculos, transações e validações de consistência)
       │
       ▼
[Camada de Repositories / Data Access] (Execução física de consultas parametrizadas com TypeORM)
       │
       ▼
[Banco de Dados SQLite]
```

*   **Controllers:** Apenas lidam com protocolo de transporte HTTP (leitura de headers, requisições, retornos de status code como `200 OK`, `400 Bad Request` ou `500`).
*   **Services:** Camada onde vivem as regras puras de negócio (ex: cálculo matemático do aumento percentual ou validação de estoque negativo). Não dependem de requisições Express, facilitando a portabilidade do código.
*   **Repositories:** Encapsulam as chamadas ao TypeORM para persistência das entidades, isolando a tecnologia do banco de dados do resto da lógica do sistema.

---

## 4. DETALHAMENTO DAS 7 SOLUÇÕES DE SEGURANÇA (Conceito A)

Para mitigar as principais ameaças do OWASP Top 10, implementamos sete defesas lógicas:

1.  **Autenticação Stateless (JWT):** O login de usuários gera um token criptográfico assinado com uma chave secreta mantida no servidor. Esse token contém dados não confidenciais (como ID e cargo) em formato codificado e deve ser enviado no cabeçalho `Authorization` de todas as requisições privadas, eliminando a dependência de cookies expostos ou armazenamento de sessões no banco de dados.
2.  **Controle de Acesso Baseado em Cargos (RBAC):** Criamos o middleware `authorizeRole.ts`. Ele intercepta as chamadas de rede no back-end e inspeciona a permissão do usuário. Caso um usuário com cargo de `visualizador` tente fazer uma requisição `POST` em `/produtos`, o servidor retorna imediatamente `403 Forbidden`, bloqueando a escrita no banco de dados, independentemente do que o front-end mostre na tela.
3.  **Criptografia Hash de Senhas (bcryptjs):** Senhas nunca são armazenadas diretamente. O sistema usa salting aleatório com algoritmo bcrypt para gerar uma assinatura criptográfica de mão única. O login realiza a comparação criptográfica segura sem decodificar a senha.
4.  **Prepared Statements (TypeORM):** Para combater o ataque clássico de **SQL Injection**, o TypeORM parametriza todas as consultas SQL enviadas ao SQLite. A entrada do usuário é tratada estritamente como dado/valor, nunca como código executável.
5.  **Headers de Segurança (Helmet):** O middleware global Helmet configura automaticamente 15+ cabeçalhos HTTP que instruem o navegador do cliente a bloquear ataques como XSS (Cross-Site Scripting), Clickjacking (bloqueando a inclusão da app em iframes ocultos) e desativa a detecção automática de tipos MIME (mitigando downloads maliciosos ocultos).
6.  **Rate Limiting (Limitador de Requisições):** Adicionado à rota de autenticação `/api/auth`, impedindo que scripts maliciosos tentem descobrir senhas via brute-force. Caso o limite de 100 requisições em 15 minutos de um único IP seja excedido, o servidor recusa a conexão temporariamente.
7.  **CORS Restrito:** A API está configurada para bloquear requisições de origens desconhecidas. Em ambiente de produção, as credenciais de CORS só permitem a entrada de requisições vindas explicitamente do domínio do front-end hospedado na Vercel.

---

## 5. DETALHAMENTO DAS 3 SOLUÇÕES DE PERFORMANCE (Conceito A)

1.  **Concorrência Paralela via `Promise.all`:** Ao renderizar a interface de gerenciamento de inventário, o React precisa carregar tanto a lista de produtos quanto as categorias ativas. Em vez de disparar a segunda chamada de rede apenas após o término da primeira (o que dobraria a latência perceptível), usamos `Promise.all`. O JavaScript dispara ambas as requisições concorrentemente, reduzindo o tempo de carregamento no front-end em 50%.
2.  **Índices de Banco de Dados (`@Index`):** Nas tabelas relacionais do SQLite, buscas e junções frequentes em grandes conjuntos de dados criam lentidão. Usamos a anotação `@Index()` na coluna `categoriaId` do modelo de Produto e na coluna `email` do modelo de Usuário. Isso gera uma estrutura de árvore binária de busca interna no banco de dados, permitindo a localização e filtragem rápida sem varreduras sequenciais longas.
3.  **Debounce na Caixa de Pesquisa Textual:** Na busca rápida de produtos no front-end, cada caractere digitado causaria um novo filtro e renderização do DOM. Implementamos um temporizador com debounce de 300ms. Se o usuário digitar rapidamente "Notebook Dell", a tela só iniciará o processamento após o usuário parar de digitar por pelo menos 300 milissegundos, reduzindo custos de renderização de CPU no dispositivo cliente.

---

## 6. TRATAMENTO GLOBAL DE ERROS E REGRAS DE NEGÓCIO REFINADAS

### 6.1. Tratamento Global de Erros
Implementamos o interceptador de erro final no Express (`errorHandler.ts`). Em produção, se o banco falhar ou ocorrer um erro imprevisto, o middleware intercepta o erro, registra o log real apenas nos logs internos do servidor, e devolve ao cliente uma resposta sanitizada (ex: `status: 500, message: "Erro interno do servidor"`), sem expor o stack trace, estruturas de banco de dados ou vulnerabilidades lógicas para possíveis atacantes.

### 6.2. Regras de Negócio Diferenciadas (Conceito A)
*   **Reajuste Percentual em Lote:** O serviço calcula de forma segura a nova margem de preços para todos os itens vinculados a uma categoria específica, validando se a alteração resulta em preços válidos e impedindo valores negativos.
*   **Ajuste Rápido de Inventário com Validação:** Permite a alteração do estoque direto na tabela. Caso o decremento faça o estoque ficar menor do que zero, o service barra a operação com uma exceção de negócio estruturada, impedindo estoques negativos em produtos.

---

## 7. O PAPEL CRÍTICO DA INTELIGÊNCIA ARTIFICIAL (IA) NO PROJETO

Durante a engenharia de software do ProfitPulse, o uso de Inteligência Artificial foi empregado de forma estratégica para potencializar e otimizar três áreas de desenvolvimento:

1.  **Refinamento de Detalhes e Lógicas de Segurança:** A IA foi utilizada para desenhar as implementações defensivas da API, auxiliando a estruturar corretamente os middlewares de validação por níveis de cargo (RBAC) e sugerindo práticas corretas de encapsulamento de erros no `errorHandler` global.
2.  **Estruturação de Conexões e Fluxos de Dados (Full-Stack Integration):** Auxiliou a desenhar o fluxo assíncrono entre a camada cliente e servidora. A IA contribuiu na correta especificação técnica dos interceptadores de requisição e resposta do Axios no front-end, mapeando de forma robusta a gravação de tokens JWT no `localStorage`, a expiração automática de sessão e o envio do token nos cabeçalhos HTTP.
3.  **Desenvolvimento do Front-end e UI/UX:** A IA teve papel importante na elaboração da lógica de estados reativos e ciclo de vida do React (como na criação do Hook de Debounce customizado para o input textual). Também auxiliou na geração do design system baseado em Vanilla CSS, colaborando com ideias de estruturação de variáveis de cores HSL, micro-interações de hover nos botões e grids responsivos.
