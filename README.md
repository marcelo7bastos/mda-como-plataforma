# MDA como Plataforma

**Infraestrutura Estratégica de Dados e Ecossistema de Inovação**

Versão **0.2.0** · 17/12/2026 · proposta técnica em elaboração, sem aprovação institucional.

> Este repositório é um ambiente de construção colaborativa de uma proposta. Não representa posicionamento oficial do Ministério do Desenvolvimento Agrário e Agricultura Familiar (MDA). Publique somente materiais cuja divulgação seja permitida e autorizada, quando necessário.

## 1. Propósito

Construir um projeto institucional que transforme dados existentes em ativos confiáveis, governados e reutilizáveis para gestão, interoperabilidade, transparência e inovação. A visão é **MDA como Plataforma**: o Ministério preserva a responsabilidade pelas políticas públicas e cria condições para que suas áreas, órgãos parceiros e organizações da sociedade desenvolvam soluções dentro das regras aplicáveis.

O projeto concreto é a Infraestrutura Estratégica de Dados: fontes de referência (Single Source of Truth — SSOT), catálogo, qualidade, integração, APIs e acesso controlado. O ecossistema e o laboratório de inovação são perspectivas de evolução, não requisitos para a primeira entrega.

Partimos das experiências relatadas de monitoramento, GAIA, CAF, PRONAF, CadÚnico, ChatMDA/USP, Meu Imóvel Rural, CAF Ativo, contratos Serpro e Dataprev e ambiente PSA. A situação técnica, os contratos, os acessos, a atribuição de responsabilidades e a autorização de divulgação serão validados com as áreas competentes. Não se pressupõe uma nova contratação, fornecedor único ou centralização física.

## 2. Como ler o projeto

- [Página inicial](docs/index.md): visão, situação e navegação.
- [Documento vivo](docs/projeto/index.md): diagnóstico, fundamentação, visão de futuro, governança, implementação e benefícios.
- [Referências](docs/referencias/index.md): legislação, estudos, benchmarking e fontes externas.
- [Evidências](docs/evidencias/index.md): inventário de casos reais, materiais e lacunas.
- [Decisões](docs/decisoes/index.md): alternativas, justificativas e situação de cada decisão.
- [Como contribuir](CONTRIBUTING.md) e [orientações aos agentes de IA](AGENTS.md).
- [Apresentação executiva](docs/apresentacao.md): síntese editorial derivada do projeto; revisar quando o conteúdo mudar.

A fonte de verdade textual são os arquivos Markdown em `docs/`. O GitHub Pages usa Jekyll para convertê-los em HTML. Não crie uma segunda versão independente em Word ou HTML do mesmo capítulo; exportações são derivados datados.

## 3. Estrutura e onde inserir novos conteúdos

```text
mda-como-plataforma/
├── README.md              # guia geral e operação
├── AGENTS.md              # regras para agentes de IA
├── CONTRIBUTING.md        # contribuição e revisão
├── CHANGELOG.md           # marcos de versão
├── .gitignore
└── docs/                  # única raiz do site publicado
    ├── index.md           # visão geral
    ├── apresentacao.md    # síntese executiva
    ├── _config.yml        # configuração Jekyll
    ├── _layouts/default.html
    ├── assets/css/site.css
    ├── projeto/           # capítulos e sumário
    ├── referencias/       # fontes externas e catálogo
    ├── evidencias/        # casos internos publicáveis e inventário
    │   └── documentos/    # somente arquivos autorizados
    └── decisoes/          # registros DEC-xxx
```

| Quero acrescentar... | Onde | O que fazer |
|---|---|---|
| Texto do projeto | `docs/projeto/` | Edite o capítulo existente; crie outro só se necessário. Atualize o índice se criar página. |
| Lei, estudo ou relatório externo | `docs/referencias/` | Registre fonte, URL oficial, data de consulta e relevância; cite o identificador REF no capítulo. |
| Caso real de atuação | `docs/evidencias/` | Crie `evd-xxx-titulo.md` a partir do modelo; atualize o catálogo; relacione ao diagnóstico. |
| PDF, XLSX, HTML ou DOCX autorizado | `docs/evidencias/documentos/` | Prefira link oficial. Se houver motivo para cópia, use nome claro e registre procedência, versão, licença e autorização. |
| Decisão relevante | `docs/decisoes/` | Crie `dec-xxx-titulo.md` a partir do modelo; registre alternativas e situação; atualize o índice. |
| Imagem/diagrama | `docs/assets/img/` | Use nome descritivo, texto alternativo, licença e fonte. Não inclua detalhes de infraestrutura protegidos. |
| Sugestão, lacuna, dúvida | GitHub Issues | Explique o problema, contexto, proposta e fonte pública, se houver. |
| Debate amplo | GitHub Discussions (opcional) | Use se habilitado e apenas para conteúdo publicável. |

Mantenha nomes de arquivos minúsculos, sem acentos, com hífens. IDs são estáveis; confira o catálogo e PRs abertos antes de escolher o próximo. Não renumere registros existentes.

### Criar uma nova página

1. Abra a pasta desejada no GitHub e escolha **Add file → Create new file**.
2. Use um nome como `evd-013-exemplo.md`.
3. Adicione o cabeçalho YAML e escreva o conteúdo em Markdown. Exemplo:

```markdown
---
layout: default
title: Exemplo de evidência
description: Resumo da contribuição
---

## Contexto
Descreva o problema e a demanda.

## Fonte
Informe URL oficial, versão e data de consulta.
```

Páginas com front matter são renderizadas pelo Jekyll; o layout já contém o título principal, portanto use `##` para as seções. Para evitar erros em subpastas, utilize links relativos ao arquivo (por exemplo, `../referencias/index.html`) ou, em HTML/Liquid, `{{ '/referencias/' | relative_url }}`. Em arquivos Markdown do repositório, links `.md` funcionam no GitHub; para o site, use os links de publicação conforme os exemplos existentes (`index.html` ou `.html`).

4. Atualize a página `index.md` da seção e o capítulo relacionado. Verifique que os links apontam para páginas que existem.
5. Abra um Pull Request (PR) para revisão. Não publique materiais em dúvida: mantenha-os no ambiente institucional autorizado.

### Acrescentar documentos

Não é necessário baixar tudo. O catálogo deve preservar o endereço oficial e uma descrição da contribuição. Para arquivos próprios autorizados, use, por exemplo, `evd-003-pronaf-2026-v01.pdf`, sem dados pessoais ou informações internas indevidas. Antes de subir qualquer arquivo, confira conteúdo, metadados, propriedades, anexos ocultos, histórico de revisão e autorização/licença. Nunca substitua uma fonte oficial por uma cópia sem indicar origem. Evite binários grandes; prefira URL oficial.

## 4. Colaboração pelo navegador (sem programar)

1. Acesse o repositório. Para sugestões, abra **Issues → New issue** (se habilitado). Para alteração concreta, abra o `.md` e clique no lápis de edição.
2. Escolha uma branch nova, por exemplo `docs/diagnostico-pronaf`, e use **Propose changes / Commit changes** para propor a mudança; abra um PR para `main`. Se não tiver permissão de escrita, use um fork público apenas para conteúdo publicável ou solicite acesso autorizado.
3. No PR descreva o objetivo, arquivos, fontes, hipóteses, testes e situação de publicação. Um colega revisa a clareza, evidências, links, privacidade e aderência ao projeto.
4. Resolva comentários; só incorpore a mudança após revisão e autorização de publicação quando exigida. A publicação é consequência de merge na branch configurada.
5. Registre no CHANGELOG marcos relevantes, não cada correção de digitação. Uma decisão estrutural exige registro DEC com link para a discussão.

A aprovação do PR é editorial e não equivale a aprovação do Ministério. Não há atribuições nominais definidas nesta versão. O responsável pelo repositório deverá configurar os acessos e indicar revisores.

## 5. Colaboração por terminal ou agente de IA

Após a criação e autorização de acesso:

```bash
git clone https://github.com/marcelo7bastos/mda-como-plataforma.git
cd mda-como-plataforma
git switch -c docs/minha-contribuicao
# edite os arquivos e revise as mudanças
git status
git diff
git add docs/projeto/01-diagnostico.md
git commit -m "docs: documentar fluxo de atendimento"
git push -u origin docs/minha-contribuicao
```

Abra o PR no navegador. Não use `git add .` indiscriminadamente em um ambiente com arquivos internos. Para usar Codex ou outro agente, peça que leia `AGENTS.md`, `README.md`, `CONTRIBUTING.md` e os capítulos/catálogos afetados. Peça alterações pequenas, fontes verificáveis, revisão do diff e validações. O agente não deve decidir sozinho publicar, mesclar ou formalizar deliberações institucionais.

## 6. Publicação inicial no GitHub

**Antes de publicar:** confirme que a criação do repositório pessoal e a divulgação dos materiais são compatíveis com as orientações institucionais. O conteúdo deste pacote é uma minuta; não contém bases brutas nem documentos internos anexados. Revise também o conteúdo textual e a identificação institucional.

### Alternativa A — GitHub CLI (Windows PowerShell, dentro da pasta extraída)

Pré-requisitos: Git e GitHub CLI (`gh`), conta autorizada. Crie inicialmente um repositório privado para revisão, se o uso dessa infraestrutura estiver autorizado. O comando abaixo não configura Pages nem torna o projeto público.

```powershell
gh auth status
# se necessário: gh auth login
git init -b main
git add README.md AGENTS.md CONTRIBUTING.md CHANGELOG.md .gitignore docs
git commit -m "docs: fundar projeto MDA como Plataforma v0.1.0"
gh repo create marcelo7bastos/mda-como-plataforma --private --source=. --remote=origin --push
```

Caso o nome já exista, não sobrescreva: confira a propriedade e o conteúdo. O proprietário sugerido é `marcelo7bastos`; adapte para uma organização institucional se apropriado. Se não houver autorização para armazenamento no GitHub, mantenha a pasta local ou em repositório institucional.

### Alternativa B — interface web

Crie um repositório vazio em https://github.com/new, com o nome `mda-como-plataforma`, sem inicializar README/licença, e copie os arquivos com Git. Também é possível enviar a estrutura pelo recurso Upload files do navegador (não envie apenas o ZIP). Preserve as subpastas.

### Ativar o portal (após autorização de divulgação)

1. Entre em **Settings → Pages**.
2. Em **Build and deployment**, escolha **Deploy from a branch**.
3. Selecione `main` e `/docs`, clique em **Save**.
4. Confira o status do deploy em **Actions/Pages**. O GitHub usa Jekyll por padrão nesse modo. Não crie `.nojekyll` (isso impediria a conversão Markdown).
5. Abra o endereço indicado na configuração. Para o nome e proprietário sugeridos, o endereço esperado será `https://marcelo7bastos.github.io/mda-como-plataforma/`, somente após publicação bem-sucedida.
6. Confira navegação, páginas, layout móvel, links externos, impressão e aviso de proposta preliminar. Não declare a publicação concluída sem verificar o site.

GitHub Pages pode publicar um site publicamente mesmo a partir de repositório privado. Disponibilidade em repositório privado depende do plano. Não é um controle de acesso para material interno. Veja [configuração do Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) e [Jekyll](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll).

### Configuração colaborativa recomendada

- **Settings → Collaborators:** convide apenas colegas autorizados e conceda o menor acesso necessário.
- **Settings → Rules/Branches:** proteja `main` e exija PR e ao menos uma revisão, se disponível no plano. Evite alterações diretas e force-push.
- Ative Issues; Discussions é opcional. Use etiquetas simples: `diagnostico`, `referencia`, `evidencia`, `governanca`, `decisao`, `revisao-publicacao`.
- Não coloque segredos no repositório, não use o GitHub pessoal como substituto do SEI ou de sistemas institucionais. Não configure publicação automática de insumos não revisados.

## 7. Prévia local (opcional)

O site não depende de backend nem framework JavaScript. Com Ruby, Bundler e as dependências do GitHub Pages instaladas em um ambiente de desenvolvimento, execute dentro de `docs/`:

```bash
bundle init
bundle add github-pages --group jekyll_plugins
bundle exec jekyll serve --baseurl ""
```

Acesse o endereço local informado pelo Jekyll. Se a instalação gerar Gemfile/Gemfile.lock, decida em PR se serão versionados (não publique `_site/`). A prévia local não é indispensável para editar Markdown. O layout usa `relative_url` para funcionar sob o subcaminho do Pages. Esta versão não usa plugins personalizados.

## 8. Governo Aberto e política de publicação

Transparência, participação, prestação de contas e inovação devem orientar tanto o conteúdo quanto a construção. Registre o que foi decidido, por quem quando apropriado, com qual fundamento, quais alternativas foram descartadas e quais pontos seguem em aberto. Use identificação funcional quando necessário e autorizado.

- **Publicável:** legislação, fontes oficiais, estatísticas devidamente agregadas, diagramas conceituais, decisões e materiais expressamente liberados quando necessário.
- **A revisar:** minutas, contratos, apresentações internas, documentação técnica, inventários e resultados inéditos. Não os anexe nem registre detalhes não públicos antes da análise.
- **Fora deste repositório:** microdados identificados, credenciais, tokens, chaves, topologia de rede, bases restritas, sigilos, dados pessoais desnecessários e conteúdo sem autorização. Use ambiente institucional autorizado.

A revisão precisa ocorrer **antes do primeiro commit/Issue/PR público**, não apenas antes do merge; o Git conserva versões anteriores. Se houver exposição indevida, interrompa novas publicações, informe os responsáveis e siga o procedimento institucional de resposta a incidentes; apagar um arquivo não elimina todas as cópias.

Não confunda infraestrutura pública com abertura indiscriminada de dados. APIs públicas, acesso interno, integração governamental e compartilhamento específico são modalidades distintas. Consulte legislação, proteção de dados, segurança e instrumentos jurídicos aplicáveis. Não atribua licença a material de terceiros ou do Ministério sem autorização; licença do repositório será discutida separadamente.

## 9. Evidência, referência e decisão

- REF: fonte externa verificável (lei, estudo, organograma). Inclua título, instituição, data, URL, artigo/página, consulta e relevância. Diferencie objetivos normativos de resultados medidos.
- EVD: caso real de atuação do MDA. Inclua demanda, atividades, resultado comprovável, fonte, condição de divulgação e aprendizado. Não invente números, autoria ou resultados.
- DEC: registro de escolha de projeto. Inclua contexto, alternativas, justificativa, situação, responsáveis se designados e consequências. Estados: **Proposta**, **Em análise**, **Aceita editorialmente**, **Formalizada institucionalmente** (apenas com ato/evidência), **Rejeitada**, **Substituída**.

Uma afirmação sobre retrabalho, por exemplo, deve remeter a EVD; a justificativa de reutilização de registros, a REF; a escolha por arquitetura federada, a DEC. Benefícios são hipóteses até a aferição de linha de base e resultados.

## 10. Roadmap de elaboração

| Marco | Entregas | Critério de conclusão |
|---|---|---|
| v0.1 | Estrutura, guias, páginas iniciais e catálogos | Arquivos coerentes, navegação conferida; publicação somente se autorizada |
| v0.2 | Inventário de evidências e diagnóstico AS-IS | Casos reais validados e lacunas registradas |
| v0.3 | Fundamentação, benchmarking e visão TO-BE | Referências verificadas e matriz de funções institucionais |
| v0.4 | Governança, arquitetura, contratos e escopo | Alternativas, responsabilidades propostas e critérios de aceite |
| v1.0 | Business Case, benefícios, riscos e apresentação | Versão editorial consolidada para submissão à alta gestão |

Os marcos não são compromissos de execução ministerial. Não há prazos, custos ou pessoas designadas nesta versão. A execução do projeto institucional dependerá de decisão formal.

## 11. Primeiras questões para a equipe

1. Levantar evidências publicáveis de GAIA, PRONAF, cruzamentos, MIR, ChatMDA, CAF Ativo e demais trabalhos.
2. Documentar demandas reais, fluxo atual, tempo gasto e etapas repetitivas.
3. Confirmar fontes oficiais, organogramas do MDA, MAPA e MGI e comparativo Executivo de Dados × Encarregado.
4. Mapear capacidades e limites dos contratos Serpro/Dataprev, confirmar identificação e funcionamento do PSA e avaliar sobreposição de serviços, em ambiente autorizado.
5. Definir primeiras bases candidatas, requisitos de segurança, curadoria e critérios de qualidade.
6. Validar a política de publicação, responsáveis editoriais e forma de participação de colegas.

## 12. Critério de aceite de cada contribuição

- [ ] A alteração resolve uma questão clara e está no arquivo adequado.
- [ ] Fontes e evidências estão rastreáveis e atualizadas; hipóteses são explícitas.
- [ ] Não há dados protegidos, metadados indevidos ou atribuições sem respaldo.
- [ ] Índices e links internos foram atualizados; título e front matter são válidos.
- [ ] A revisão editorial e as autorizações necessárias foram registradas.
- [ ] A decisão relevante tem registro próprio e a apresentação foi atualizada se afetada.

**Situação da v0.1:** estrutura inicial, não projeto aprovado. Não houve verificação dos contratos, inventário completo, homologação do deploy ou autorização de divulgação.


## Base de conhecimento documental (v0.2)

Comece pelo [Mapa de Conhecimento](docs/referencias/MAPA_CONHECIMENTO.md), consulte o [catálogo normativo](docs/referencias/legislacao/index.md) e leia os fichamentos breves. Para fundamentar afirmações, confira a fonte original e a vigência. Acrescente novas fontes usando o [modelo](docs/referencias/modelo-fichamento.md), atualize o mapa e preserve uma única cópia por documento quando permitido. Os HTMLs originais ficam em `fontes/legislacao/` fora do site; o script `python scripts/coletar_legislacao.py` recupera fontes oficiais em ambiente com internet, registra integridade e não publica automaticamente. Revise a coleta antes de commit. Não confunda fichas, URLs localizadas e cópias efetivamente recuperadas.
