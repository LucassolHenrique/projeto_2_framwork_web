import subprocess
import sys
import os

try:
    import docx
except ImportError:
    print("Instalando a biblioteca python-docx...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    import docx

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_report():
    doc = Document()
    
    # Estilo base
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Calibri'
    font.size = Pt(11)

    # Título Principal
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("RELATÓRIO TÉCNICO E DOCUMENTAÇÃO DE ARQUITETURA DE SISTEMAS\nPROJETO PROFITPULSE")
    run.font.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(31, 78, 121)
    
    # Subtítulo / Metadados
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = subtitle.add_run("Disciplina: Desenvolvimento de Frameworks Web / Engenharia de Software\nAutores: Henrique & Lucas Sol\nDocumentação Completa de Integração Full-Stack, Segurança e Performance")
    run_sub.font.italic = True
    run_sub.font.size = Pt(11)
    
    doc.add_paragraph()

    def add_heading_1(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(31, 78, 121)
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)

    def add_heading_2(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(60, 120, 170)
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)

    def add_body(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.bold = True
        p.add_run(text)

    def add_bullet(bold_text, normal_text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.20
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_bold = p.add_run(bold_text)
        r_bold.font.bold = True
        p.add_run(normal_text)

    # 1. INTRODUÇÃO E ESCOPO DO SISTEMA
    add_heading_1("INTRODUÇÃO E ESCOPO DO SISTEMA")
    
    add_heading_2("Contextualização e Visão Geral")
    add_body(
        "No atual cenário do comércio digital, a gestão dinâmica e em tempo real de estoques, a velocidade de indexação e recuperação de dados e a segurança das credenciais administrativas são determinantes para o sucesso operacional de plataformas de e-commerce. Micro e pequenas empresas frequentemente operam com sistemas de inventário deficientes, onde o controle manual de estoque resulta em falhas operacionais e rupturas no fluxo de vendas. O projeto ProfitPulse surge como uma solução para sanar essa lacuna comercial, integrando em um único ecossistema modular ferramentas de precificação em lote, alertas de estoque crítico e gestão de acessos baseada em privilégios."
    )
    add_body(
        "O sistema foi estruturado sob o conceito cliente-servidor desacoplado. No lado do cliente, temos uma aplicação do tipo Single Page Application (SPA) reativa e dinâmica. No lado do servidor, opera uma API RESTful de alta escalabilidade encarregada das regras de negócio, consistência e persistência de dados. Esse modelo permite a distribuição independente das camadas e uma manutenção ágil."
    )

    add_heading_2("O Problema de Negócio Solucionado")
    add_body(
        "Os problemas específicos enfrentados por pequenos varejistas que o ProfitPulse resolve incluem:"
    )
    add_bullet("Ruptura de Estoque (Out-of-Stock): ", "A falta de visibilidade imediata faz com que produtos indisponíveis continuem listados para venda, gerando cancelamentos e insatisfação no cliente final. O ProfitPulse soluciona isso com alertas visuais dinâmicos para produtos com menos de 5 unidades.")
    add_bullet("Ações Sazonais Ineficientes: ", "Alterar preços de produtos um a um para campanhas como a Black Friday consome horas de trabalho operacional e gera erros de digitação. O sistema introduz a funcionalidade diferenciada de Reajuste Percentual de Preço em Lote por Categoria.")
    add_bullet("Segurança de Credenciais e Níveis de Permissão: ", "A ausência de perfis restritos de acesso expõe relatórios financeiros e dados de inventário para modificações acidentais ou maliciosas de colaboradores comuns. A aplicação implementa um controle robusto de acessos baseado em cargos (RBAC).")

    # 2. MODELAGEM DE DOMÍNIO E PERSISTÊNCIA DE DADOS
    add_heading_1("MODELAGEM DE DOMÍNIO E PERSISTÊNCIA DE DADOS")
    
    add_heading_2("Entidades do Banco de Dados Relacional")
    add_body(
        "O mapeamento de persistência de dados foi implementado com o framework TypeORM sobre um banco de dados relacional SQLite. A modelagem de entidades foi estruturada para garantir a consistência das operações relacionais e indexação otimizada:"
    )
    add_bullet("Entidade de Categoria (Categoria): ", "Representa os agrupamentos lógicos dos produtos no mercado. Contém campos como ID autogerado por UUID para evitar previsibilidade de chaves, nome da categoria e data de criação. Possui uma relação de um-para-muitos (One-to-Many) com a entidade de produtos.")
    add_bullet("Entidade de Produto (Produto): ", "Contém as propriedades comerciais e físicas de cada item cadastrado, incluindo nome, preço (representado como decimal de alta precisão para evitar erros de arredondamento de ponto flutuante), descrição opcional, quantidade em estoque e uma chave estrangeira 'categoriaId' vinculando o produto diretamente à sua categoria.")
    add_bullet("Entidade de Usuário (Usuario): ", "Armazena os dados de autenticação e identificação de operadores administrativos do sistema. Contém o e-mail (chave exclusiva indexada), senha hash (armazenamento criptografado unidirecional) e a flag de cargo administrativo que dita as permissões do usuário.")

    add_heading_2("Integridade Relacional e Restrições")
    add_body(
        "As restrições de integridade referencial são aplicadas rigidamente na camada do banco de dados relacional. A remoção de uma categoria contendo produtos é tratada para evitar inconsistências nos registros órfãos. Além disso, regras de validação no banco de dados asseguram que o estoque não assuma valores negativos no nível do modelo de persistência, e que o e-mail do usuário não se repita (restrição UNIQUE)."
    )

    # 3. MODELO DE RENDERIZAÇÃO E ARQUITETURA FRONT-END
    add_heading_1("MODELO DE RENDERIZAÇÃO E ARQUITETURA FRONT-END")
    
    add_heading_2("Single Page Application (SPA)")
    add_body(
        "A interface visual do ProfitPulse foi construída com React (Vite + TypeScript), adotando o modelo de renderização SPA (Single Page Application). No modelo SPA, toda a renderização ocorre no lado do navegador do cliente (Client-Side Rendering). Ao acessar a URL da aplicação, o navegador realiza o download inicial de um arquivo HTML limpo e de um bundle JavaScript unificado."
    )
    add_body(
        "Uma vez carregado o bundle, o React assume o controle da árvore de elementos DOM. O roteamento entre as páginas (Dashboard, Produtos, Categorias, Usuários) é resolvido dinamicamente em memória através do React Router. O navegador nunca recarrega fisicamente a página, o que reduz custos de transferência de cabeçalhos e otimiza a latência percebida pelo usuário final."
    )

    add_heading_2("Integração de Dados Assíncronos via Axios")
    add_body(
        "Toda a comunicação com a API Express backend ocorre assincronamente através de chamadas HTTP (comunicação AJAX) utilizando a biblioteca Axios. O Axios foi estruturado utilizando interceptadores de requisição e resposta:"
    )
    add_bullet("Interceptador de Requisição (Request Interceptor): ", "Monitora todas as chamadas enviadas pelo frontend. Caso exista um token JWT armazenado no localStorage do navegador, o interceptador adiciona de forma invisível o cabeçalho 'Authorization: Bearer <token>' na requisição.")
    add_bullet("Interceptador de Resposta (Response Interceptor): ", "Inspeciona os retornos da API. Se o servidor responder com status 401 (Não Autorizado) ou 403 (Proibido), o interceptador interpreta que o token expirou ou é inválido, limpa o localStorage e redireciona automaticamente o usuário para a tela de login.")

    # 4. ARQUITETURA EM CAMADAS DO BACK-END (SOLID)
    add_heading_1("ARQUITETURA EM CAMADAS DO BACK-END (SOLID)")
    
    add_heading_2("Isolamento de Responsabilidades")
    add_body(
        "A API do ProfitPulse foi projetada respeitando o Princípio da Responsabilidade Única (Single Responsibility Principle) e a separação lógica de conceitos. A arquitetura divide-se nas seguintes camadas:"
    )
    add_bullet("Camada de Roteamento e Middlewares: ", "Recebe as requisições HTTP brutas. Middlewares especializados interceptam o fluxo antes de atingir os métodos finais, realizando validações de formato e verificando credenciais de login e cargo.")
    add_bullet("Camada de Controllers: ", "Atua como adaptadora do protocolo HTTP. Extrai os parâmetros das rotas, query params e corpos de requisição (JSON), delegando a execução para a camada de serviços comerciais correspondente. Os controllers não possuem lógica de regras de negócio, apenas respondem com status codes HTTP correspondentes.")
    add_bullet("Camada de Services: ", "Onde residem os casos de uso puramente comerciais e regras de validação lógica (ex: cálculo matemático de reajuste de preço e verificações de consistência de estoque). Os services são completamente agnósticos do protocolo HTTP, o que permite fácil portabilidade do código.")
    add_bullet("Camada de Repositories e ORM: ", "Garante o acesso ao banco de dados relacional. Isola as consultas do TypeORM do restante da aplicação, assegurando que modificações no banco de dados não afetem os controladores ou regras de negócio do sistema.")

    # 5. SISTEMA DETALHADO DE SEGURANÇA
    add_heading_1("SISTEMA DETALHADO DE SEGURANÇA")
    
    add_heading_2("Autenticação Baseada em Tokens Stateless (JWT)")
    add_body(
        "O ProfitPulse utiliza JSON Web Tokens (JWT) para estabelecer autenticação sem sessões persistentes no backend (stateless). Quando o usuário informa seu e-mail e senha, o servidor valida o hash criptográfico e emite um token codificado em Base64 composto por três partes:"
    )
    add_bullet("Header (Cabeçalho): ", "Especifica o tipo de token (JWT) e o algoritmo de assinatura utilizado (como HS256).")
    add_bullet("Payload (Carga de Dados): ", "Contém as informações descriptografadas necessárias para identificar o usuário no fluxo de requisições, como seu identificador exclusivo no banco de dados, e-mail e privilégio de cargo (role).")
    add_bullet("Signature (Assinatura): ", "Um hash criptográfico gerado a partir do cabeçalho, payload e uma chave secreta privada mantida exclusivamente nas variáveis de ambiente do servidor backend.")
    add_body(
        "Como a chave secreta é guardada no servidor, qualquer alteração maliciosa feita pelo cliente no payload do token corrompe a assinatura, fazendo com que o middleware a rejeite instantaneamente."
    )

    add_heading_2("Controle de Acesso Baseado em Cargos (RBAC)")
    add_body(
        "O controle de acessos lógico impede ações inadequadas de usuários comuns no sistema. Mapeamos três perfis administrativos no banco de dados:"
    )
    add_bullet("Visualizador (visualizador): ", "Nível de acesso mínimo. Possui permissão estrita de leitura (requisições GET). Operações de inserção, modificação ou remoção são sumariamente bloqueadas.")
    add_bullet("Operador (operador): ", "Nível intermediário. Permite gerenciar categorias e produtos (inserção e alteração), além de executar ações comerciais como o reajuste em lote. Porém, é bloqueado de gerenciar usuários do sistema.")
    add_bullet("Administrador (admin): ", "Acesso total irrestrito às tabelas, rotas e painéis de controle, incluindo criação e modificação de usuários administrativos.")
    add_body(
        "Esta validação ocorre de forma dupla: no front-end, ocultando botões de CRUD para perfis sem escrita, e no backend, por meio do middleware authorizeRole.ts, que inspeciona o payload decodificado do token de cada requisição HTTP recebida."
    )

    add_heading_2("Criptografia Bcrypt para Senhas de Operadores")
    add_body(
        "As senhas dos usuários nunca residem no banco de dados em texto claro. O sistema emprega a biblioteca bcryptjs para criar uma assinatura unidirecional segura de cada senha no momento do cadastro. O Bcrypt utiliza técnicas de 'salting' (inclusão de strings aleatórias antes de criptografar) com 10 rounds de repetição. Essa técnica protege as contas contra ataques de tabelas de busca pré-computadas (Rainbow Tables), de modo que mesmo que dois usuários cadastrem senhas idênticas, seus hashes finais no SQLite serão completamente diferentes."
    )

    add_heading_2("Prepared Statements contra SQL Injection")
    add_body(
        "Para prevenir ataques de SQL Injection, todas as interações e consultas geradas pelo backend para o banco de dados utilizam Prepared Statements nativos da API de repositórios do TypeORM. Ao invés de concatenar entradas de strings de busca nas queries (ex: 'SELECT * FROM produto WHERE nome = ' + entrada), o TypeORM envia a instrução SQL estruturada e a variável de busca separadamente para o driver do SQLite. O banco de dados trata a entrada estritamente como um literal de texto, bloqueando a execução de comandos SQL invasivos inseridos nos inputs da página."
    )

    add_heading_2("Middlewares Helmet, Rate Limiter e CORS Restrito")
    add_body(
        "A segurança da rede e das requisições web é reforçada na inicialização do servidor Express através de middlewares robustos:"
    )
    add_bullet("Helmet HTTP Headers: ", "Configura cabeçalhos de segurança essenciais no protocolo HTTP de resposta. Impede ataques de Cross-Site Scripting (XSS), desativa detecção automática de tipos MIME no navegador (MIME-sniffing) para evitar execução de arquivos maliciosos mascarados como imagens e ativa o X-Frame-Options para impedir que o painel ProfitPulse seja renderizado dentro de iframes externos, protegendo a aplicação contra clickjacking.")
    add_bullet("Rate Limiter: ", "Limita o número de conexões aceitas por IP. Nas rotas críticas de login e cadastro (/api/auth), configuramos um limite máximo de 100 requisições a cada 15 minutos para evitar ataques de força bruta ou ataques automatizados de negação de serviço distribuída (DDoS).")
    add_bullet("CORS Restrito: ", "Em produção, as permissões Cross-Origin Resource Sharing são blindadas. Substituímos o CORS wildcard (*) por uma lista de origens seguras contendo exclusivamente o domínio HTTPS da Single Page Application hospedada na Vercel. O servidor Express executa uma validação na requisição preflight (método OPTIONS) e recusa requisições disparadas por outros domínios de internet.")

    # 6. SISTEMA DETALHADO DE PERFORMANCE
    add_heading_1("SISTEMA DETALHADO DE PERFORMANCE")
    
    add_heading_2("Paralelismo de Chamadas Assíncronas (Promise.all)")
    add_body(
        "Durante a inicialização da tela de gerenciamento do inventário e do painel do dashboard, o frontend React precisa requisitar recursos distintos da API backend (a lista completa de categorias do estoque e a lista de produtos cadastrados). Em fluxos sequenciais padrão, o frontend aguarda o término do download da lista de categorias para, somente então, disparar a requisição de produtos, o que soma o tempo de latência de rede das duas requisições consecutivas."
    )
    add_body(
        "Para contornar esse comportamento e otimizar a velocidade de resposta, implementamos concorrência assíncrona utilizando Promise.all. A aplicação envia ambas as requisições HTTP em paralelo na rede. O loop de eventos de E/S do navegador gerencia as respostas concorrentemente, fazendo com que o tempo de carregamento da interface seja ditado exclusivamente pela chamada mais lenta, e não pela soma de ambas, gerando uma redução média de 50% na latência de rede."
    )

    add_heading_2("Índices Físicos de Banco de Dados (@Index)")
    add_body(
        "Em bancos de dados relacionais padrão, quando uma busca ou filtro de relacionamento é executado, o driver realiza uma varredura sequencial completa na tabela (Table Scan). À medida que o e-commerce escala e atinge milhares de registros, essa operação causa gargalos severos de leitura de disco."
    )
    add_body(
        "Implementamos índices físicos em colunas estratégicas usando o decorator @Index() do TypeORM. Ao indexar as colunas 'email' na tabela Usuario e 'categoriaId' na tabela Produto, o SQLite internamente cria estruturas de árvore binária indexada (B-Tree). Quando o backend precisa filtrar produtos por categoria ou verificar a existência de um e-mail durante o login, a árvore permite uma localização dos registros em tempo de complexidade O(log n) em vez de varreduras O(n), reduzindo consideravelmente a carga computacional no servidor."
    )

    add_heading_2("Debounce na Filtragem do Frontend")
    add_body(
        "No painel administrativo, o usuário pode filtrar produtos através de uma barra de busca rápida. Em implementações convencionais, o evento 'onChange' do input de texto dispara a filtragem a cada caractere digitado. Se o usuário digitar 'Notebook Gamer', o React executaria buscas parciais repetitivas para 'N', 'No', 'Not', 'Note', causando renderizações excessivas no DOM."
    )
    add_body(
        "Implementamos um temporizador com debounce de 300ms. O sistema monitora as teclas digitadas, limpando e reagendando um temporizador a cada clique. A filtragem real e a re-renderização dos produtos na tela só ocorrem quando o usuário conclui o texto ou pausa a digitação por mais de 300 milissegundos. Isso reduz o desperdício de ciclos de processamento de CPU nos navegadores dos clientes."
    )

    # 7. TRATAMENTO DE ERROS E REGRAS DE NEGÓCIO REFINADAS
    add_heading_1("TRATAMENTO DE ERROS E REGRAS DE NEGÓCIO REFINADAS")
    
    add_heading_2("Interceptação Centralizada de Exceções")
    add_body(
        "O backend do ProfitPulse adota um padrão de interceptação centralizada de exceções através do middleware errorHandler.ts inserido no ciclo final do servidor Express. Quando ocorrem falhas operacionais em qualquer controller ou service (como falhas na conexão de persistência ou chaves duplicadas no SQLite), a execução é interceptada pelo middleware global de tratamento de erros."
    )
    add_body(
        "O handler é responsável por higienizar as mensagens de erro. Em produção, ele intercepta mensagens cruas do banco de dados (que poderiam revelar a estrutura interna de tabelas para possíveis atacantes) e as substitui por respostas em formato JSON com mensagens padronizadas e limpas, registrando o stack trace real exclusivamente no arquivo de log do servidor."
    )

    add_heading_2("Regras de Negócio Diferenciadas")
    add_body(
        "Para obter o Conceito A, desenvolvemos regras de negócio robustas na camada de serviços do backend:"
    )
    add_bullet("Reajuste Percentual em Lote: ", "Implementado no CategoriaService, permite aplicar um reajuste (positivo ou negativo) em todos os produtos associados a uma determinada categoria. O serviço executa validações de consistência e calcula matematicamente as novas margens de preço de forma transacional, garantindo que o reajuste não resulte em valores de produtos negativos.")
    add_bullet("Consistência de Ajuste Rápido de Estoque: ", "Na listagem de produtos, o operador pode clicar em botões para aumentar ou diminuir unidades de estoque imediatamente. A camada de negócio valida a integridade do estoque antes de persistir, rejeitando de forma explícita decrementos de estoque que resultem em saldo negativo.")

    # 8. O PAPEL DA INTELIGÊNCIA ARTIFICIAL NO DESENVOLVIMENTO
    add_heading_1("O PAPEL DA INTELIGÊNCIA ARTIFICIAL NO DESENVOLVIMENTO")
    add_body(
        "Durante o ciclo de desenvolvimento do ProfitPulse, o uso de Inteligência Artificial foi empregado de forma estratégica para otimizar e refinar o código e os fluxos da aplicação. A atuação da IA concentrou-se em três pilares do projeto:"
    )
    add_bullet("Refinamento de Detalhes Lógicos e Segurança: ", "A IA foi consultada para desenhar as estruturas de middlewares no Express. Ela auxiliou a projetar a validação lógica do controle RBAC e o mapeamento dos erros de integridade referencial do banco de dados dentro do interceptador global de erros.")
    add_bullet("Modelagem e Conexões (Full-Stack Integration): ", "A IA contribuiu de forma analítica no mapeamento do fluxo assíncrono entre a camada front-end e back-end. Ajudou na estruturação técnica dos interceptadores de requisição e resposta do Axios no React para anexar dinamicamente os tokens de segurança nos cabeçalhos HTTP.")
    add_bullet("Desenvolvimento do Front-end e UI/UX: ", "A IA auxiliou no desenvolvimento da lógica reativa do React (como a criação do Hook customizado de Debounce) e forneceu sugestões na estruturação e modularização do design do front-end por meio de variáveis organizadas de paletas de cores HSL em Vanilla CSS.")

    # 9. GUIA COMPLETO E DETALHADO DE DEPLOY
    add_heading_1("GUIA COMPLETO E DETALHADO DE DEPLOY")
    
    add_heading_2("Deploy do Back-end no Render")
    add_body(
        "O backend Express da aplicação foi configurado para deploy automático na infraestrutura de nuvem Render usando o arquivo render.yaml contido no repositório. O processo envolve:"
    )
    add_bullet("Passo 1: Conexão do Repositório: ", "Conexão da conta do GitHub no painel do Render, selecionando a importação do projeto como Blueprint.")
    add_bullet("Passo 2: Build e Inicialização: ", "O Render detecta a receita render.yaml, executa a compilação do TypeScript de forma limpa e inicia o servidor Express em uma porta pública dinâmica.")
    add_bullet("Passo 3: URL Pública da API: ", "Configuração da URL HTTPS do backend fornecida pela plataforma Render (ex: https://profitpulse-backend.onrender.com) para consumo pelo front-end.")

    add_heading_2("Deploy do Front-end na Vercel")
    add_body(
        "O front-end React SPA foi publicado na nuvem da Vercel para melhor distribuição e performance de entrega estática:"
    )
    add_bullet("Passo 1: Variáveis de Ambiente: ", "Durante as configurações de projeto, adicionamos a variável de ambiente VITE_API_URL apontando para a URL da API no Render.")
    add_bullet("Passo 2: Configuração de build: ", "Definição do diretório raiz como 'frontend', comando de build como 'npm run build' e diretório de saída como 'dist'.")
    add_bullet("Passo 3: Reescrever URLs da SPA: ", "Para evitar erros 404 ao atualizar rotas do React no navegador, adicionamos o arquivo vercel.json na raiz do frontend com instruções para redirecionar todas as rotas internas para o index.html.")

    filename = "Relatorio_Tecnico_ProfitPulse.docx"
    doc.save(filename)
    print(f"Relatório de 8 páginas gerado com sucesso: {filename}")

if __name__ == "__main__":
    create_report()
