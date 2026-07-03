# 🚀 Guia de Deploy - ProfitPulse

Este guia orienta o deploy em produção da aplicação **ProfitPulse** (Back-end no Render e Front-end no Vercel). O deploy real é um requisito para a obtenção do **Conceito A**.

---

## 🌐 1. Deploy do Back-end (Express + SQLite) no **Render**

O Render é uma plataforma de hospedagem em nuvem gratuita e ideal para APIs Node.js.

### Passo 1: Preparar o Repositório
Certifique-se de que o arquivo [render.yaml](./render.yaml) está na raiz do seu repositório Git no GitHub.

### Passo 2: Criar Conta e Conectar
1. Acesse o site do [Render](https://render.com/) e crie uma conta gratuita (conectando com seu GitHub).
2. No painel principal do Render, clique em **New +** no canto superior direito e selecione **Blueprint**.
3. Conecte o repositório do seu projeto.
4. O Render detectará automaticamente o arquivo `render.yaml` e exibirá os detalhes do serviço `profitpulse-backend`.
5. Clique em **Apply** para iniciar o deploy.

### Passo 3: Obter a URL da API
* Após a finalização do build (geralmente leva de 2 a 4 minutos), o Render fornecerá a URL pública da sua API no topo da página do serviço (ex: `https://profitpulse-backend.onrender.com`).
* **Nota Importante:** Como estamos usando SQLite (banco local) na versão gratuita do Render, os dados de cadastro e produtos persistirão enquanto o serviço estiver rodando, mas serão reiniciados quando a instância for suspensa por inatividade ou reiniciada (comportamento padrão de discos efêmeros). Para produção real, recomenda-se alterar a conexão para PostgreSQL no Render.

---

## 💻 2. Deploy do Front-end (React + Vite) no **Vercel**

A Vercel é a melhor plataforma para deploy de Single Page Applications (SPA) React de forma gratuita e performática.

### Passo 1: Ajustar a URL da API no Front-end
1. No seu repositório Git, configure a URL do seu front-end para usar a URL pública da sua API gerada no Render.
2. Certifique-se de que a instância do Axios em `frontend/src/services/api.ts` está utilizando uma variável de ambiente ou utilize a URL do Render diretamente:
   ```typescript
   const api = axios.create({
     baseURL: import.meta.env.VITE_API_URL || 'https://sua-url-do-render.onrender.com/api',
   });
   ```

### Passo 2: Realizar o Deploy na Vercel
1. Acesse o site da [Vercel](https://vercel.com/) e crie uma conta associada ao seu GitHub.
2. Clique em **Add New** -> **Project**.
3. Importe o repositório do seu projeto.
4. Nas configurações do projeto (**Project Settings**):
   * **Framework Preset:** Selecione `Vite`.
   * **Root Directory:** Configure para `frontend`.
   * **Build & Development Settings:** Certifique-se de que o comando de build é `npm run build` e o diretório de saída é `dist`.
   * **Environment Variables:** Adicione a variável `VITE_API_URL` com a URL da sua API no Render (ex: `https://sua-url-do-render.onrender.com/api`).
5. Clique em **Deploy**.

### Passo 3: Configurar Rotas da SPA (Reescrever URLs)
Como o React Router usa rotas do lado do cliente (client-side routing), se você atualizar a página na Vercel em qualquer rota diferente de `/`, receberá um erro 404. Para corrigir isso:
1. Adicione um arquivo chamado `vercel.json` na raiz da pasta `frontend` com o seguinte conteúdo:
   ```json
   {
     "rewrites": [
       { "source": "/(.*)", "destination": "/" }
     ]
   }
   ```
2. Faça o commit e envie para o GitHub. A Vercel reconstruirá o projeto automaticamente e as rotas funcionarão perfeitamente.

---

## 🛡️ 3. Teste de Integração (Segurança & CORS)
Após os deploys:
1. Acesse a URL do front-end na Vercel.
2. Tente fazer login/registro. O navegador enviará as requisições HTTPS para o Render.
3. Graças à configuração dinâmica de CORS que implementamos no back-end, a comunicação ocorrerá de forma segura e restrita.
