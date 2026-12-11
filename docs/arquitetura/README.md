# Arquitetura do SkySpell · Modelo C4

[← Documentação](../README.md)

**Nesta página:** [Por que começa pelo MVP](#por-que-a-arquitetura-começa-pelo-mvp-e-não-pelo-app) · [Etapas × C4](#como-as-etapas-do-projeto-cruzam-com-o-c4) · [Como ler](#como-ler-os-diagramas) · [1 · Contexto](#nível-1--contexto-do-mvp) · [2 · Containers](#nível-2--containers-do-mvp) · [Fluxo dinâmico](#fluxo-dinâmico--do-convite-à-decisão-da-semana-5) · [App (hipótese)](#nível-1--contexto-do-app-hipótese) · [Próximos passos](#próximos-passos)

> **Versão interativa:** [`interativo.html`](interativo.html) mostra os mesmos diagramas com menu, destaque ao passar o mouse e zoom. Para abrir, veja [como abrir as páginas interativas](../../design/prototipo/README.md#como-abrir).

A arquitetura está desenhada no [modelo C4](https://c4model.com/), de Simon Brown. Ele mostra um sistema em níveis de zoom, como um mapa: primeiro o país (quem usa e com quem o sistema conversa), depois as cidades (as partes do sistema), depois as ruas (o miolo de cada parte).

## Por que a arquitetura começa pelo MVP, e não pelo app

O SkySpell segue a ordem que o MBA da Tera ensina: **descobrir antes de construir**. Em produto, isso quer dizer validar o problema e a solução com pessoas reais antes de escrever software.

| O que a Tera ensina | Como isso aparece no SkySpell |
|---|---|
| **Product Discovery** (MBA, Módulo 02): entender o problema com pessoas reais antes de decidir a solução | O projeto começa com entrevistas ([roteiro](../../discovery/roteiro-de-entrevista.md)) e uma [Matriz CSD](../../discovery/matriz-csd.md) com as suposições a provar |
| **MVP** (Digital Product Leadership, Módulo 03): o menor teste que gera aprendizado | Um **MVP Mágico de Oz**: a pessoa vive a experiência do SkySpell pelo WhatsApp, e o time faz à mão o que o app faria ([ADR-0001](../decisoes/ADR-0001-mvp-magico-de-oz-antes-do-app.md)) |
| **OKR e métricas** (MBA, Módulo 01): decidir com dados, não com opinião | Na **semana 5 do MVP**, os KRs dizem se o método funciona: **seguir, ajustar ou parar** ([Ato III](../03-roadmap-e-crescimento.md#okr-da-etapa)) |
| **Pirâmide de Product-Market Fit** ([Dan Olsen](https://www.mindtheproduct.com/the-playbook-for-achieving-product-market-fit/)) e **Customer Development** ([Steve Blank](https://www.cs.princeton.edu/courses/archive/spring19/cos448/four_steps_chapter_2.pdf)) | Cliente e necessidade primeiro; funcionalidades e experiência depois |

Por isso a arquitetura desenhada **em detalhe** é a do MVP, que é o sistema que existe agora. O app só ganha os níveis 2 e 3 depois da decisão da semana 5. Se o MVP mostrar que o método precisa mudar, um app desenhado antes viraria retrabalho.

> **A semana 5** é a última fase do MVP Mágico de Oz: semana 0 (preparação e entrevistas), semanas 1 a 4 (3 sessões por semana) e semana 5 (medir e decidir).

## Como as etapas do projeto cruzam com o C4

![Quadro que cruza as etapas do projeto com os níveis do C4: o MVP tem contexto, containers e fluxo desenhados; a decisão da semana 5 é o portão; o app tem só o contexto como hipótese, e os níveis 2 e 3 vêm depois](img/cruzamento-etapas-c4.svg)

| Nível do C4 | MVP Mágico de Oz (agora) | App PWA (depois) |
|---|---|---|
| 1 · Contexto | ✅ [Desenhado](#nível-1--contexto-do-mvp) | 🟡 [Hipótese](#nível-1--contexto-do-app-hipótese) |
| 2 · Containers | ✅ [Desenhado](#nível-2--containers-do-mvp) | ⏸️ Depois da semana 5 |
| 3 · Componentes | — Não se aplica: o MVP não tem software próprio | ⏸️ Depois do nível 2 do app |
| Fluxo dinâmico | ✅ [Desenhado](#fluxo-dinâmico--do-convite-à-decisão-da-semana-5) | ⏸️ Depois da semana 5 |

## Como ler os diagramas

Os diagramas usam as cores do app ([identidade visual](../../design/identidade-visual.md)). Cada diagrama traz a própria legenda, como o modelo C4 recomenda.

| Cor | Tipo | O que é |
|---|---|---|
| Cinza-escuro, com "cabeça" | **[Pessoa]** | Quem usa ou opera o sistema |
| Verde-limão | **[Sistema]** | O SkySpell, o sistema em foco |
| Branco com contorno cinza | **[Container]** | Uma parte do SkySpell que guarda dados ou faz algo (aqui: documentos, arquivos e uma planilha) |
| Cinza-claro | **[Sistema externo]** | Algo de fora que o SkySpell usa, como o WhatsApp |
| Cinza-claro, no fluxo | Registro | No fluxo dinâmico, o que entra na planilha |
| Contorno tracejado | **Hipótese** | Ainda não decidido |
| Moldura tracejada | Fronteira | O que está dentro dela é do SkySpell |

As setas mostram quem faz o quê com quem, e o texto de cada seta diz a ação. **[validar]** marca o que ainda precisa de confirmação.

---

## Nível 1 · Contexto do MVP

**Pergunta que responde:** quem participa do MVP e com o que ele conversa?

![Diagrama de contexto do MVP Mágico de Oz: o aluno faz as sessões pelo WhatsApp, o time SkySpell opera o MVP, e a Azure AI Speech gera os áudios](img/n1-contexto-mvp.svg)

- O **aluno** só fala com o WhatsApp. Ele não instala nada.
- O **time SkySpell** prepara as sessões, corrige cada ditado e mede os resultados.
- A **Azure AI Speech** gera os áudios das frases, em velocidade normal e devagar. Essa escolha foi a preferência registrada em 04/12/2026 e ainda é **[validar]**.

## Nível 2 · Containers do MVP

**Pergunta que responde:** de que partes o MVP é feito e como elas se ligam?

![Diagrama de containers do MVP: roteiro das sessões, biblioteca de áudios, planilha do MVP e regras de diagnóstico, ligados ao aluno, ao time, ao WhatsApp e à Azure AI Speech](img/n2-containers-mvp.svg)

Nenhum container é software próprio: são documentos, arquivos e uma planilha. É isso que faz o MVP ser barato e rápido.

| Container | O que guarda | Quem escreve | Onde fica | Dados pessoais? |
|---|---|---|---|---|
| Roteiro das sessões | Frases autorais e a ordem de cada sessão | Time | Este repositório (`discovery/`) | Não |
| Regras de diagnóstico | Os tipos de erro (Ouvido, Português, Juntou, Outro) e as regras do Termômetro | Time | Este repositório ([Ato II](../02-solucao-e-diferenciais.md#como-o-diagnóstico-funciona)) | Não |
| Biblioteca de áudios | Os MP3 de cada frase | Time, com a Azure | Fora do repositório (arquivos pesados) **[validar onde]** | Não |
| Planilha do MVP | Respostas e resultados de cada aluno | Time | **Fora deste repositório**, com acesso só do time | **Sim**: nunca entra aqui |

## Fluxo dinâmico · do convite à decisão da semana 5

**Pergunta que responde:** em que ordem as coisas acontecem, e quem faz cada passo?

Cada **raia** (coluna) é um participante: o aluno, o time, os sistemas externos e a planilha. Os **losangos** são decisões, e as setas que sobem mostram quando o processo volta atrás.

![Fluxo dinâmico do MVP em raias: do convite à decisão da semana 5, com o loop das sessões e três decisões](img/fluxo-dinamico-mvp.svg)

| Decisão | O que acontece |
|---|---|
| **Termômetro × acerto** | O que a pessoa sente e o que ela acertou mudam a próxima sessão. Achou difícil e errou: explicação nova, em passos menores. Achou fácil e acertou: avança |
| **Fim da semana 4?** | Se não, volta ao passo 3 para a próxima sessão (3 por semana) |
| **Diferencial provado?** | **Seguir:** o app PWA entra e ganha os níveis 2 e 3. **Ajustar:** refaz o MVP a partir do passo 3. **Parar:** volta ao Discovery para rever o problema |

## Nível 1 · Contexto do app (hipótese)

**Pergunta que responde:** se a decisão for seguir, com o que o app vai conversar?

![Diagrama de contexto do app, hipótese: o aluno usa o app SkySpell (PWA), que usa a Azure AI Speech, um modelo de linguagem em aberto e a notificação do navegador](img/n1-contexto-app.svg)

O que já está decidido para o app:

- **PWA antes das lojas** ([ADR-0002](../decisoes/ADR-0002-pwa-antes-das-lojas.md)): funciona no navegador e pode ser instalado na tela do celular.
- **No iPhone, a notificação só funciona com o app adicionado à Tela de Início** ([WebKit](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)). O onboarding precisa ensinar esse passo, porque os lembretes de D+7 e D+30 dependem dele.
- **A avaliação de pronúncia por fonema fica para depois do MVP.**
- **O modelo de linguagem é uma dúvida em aberto** (D4 da [Matriz CSD](../../discovery/matriz-csd.md)): fornecedor e custo por aluno.

## Próximos passos

- [ ] Decidir onde ficam os áudios do MVP e quem tem acesso à planilha ([EA-03 e EA-04](../../discovery/em-aberto.md)).
- [ ] Depois da semana 5, se a decisão for seguir: nível 2 do app (front-end PWA, back-end, banco e integrações) e o fluxo dinâmico dentro do app.
- [ ] Depois do nível 2: nível 3 dos containers com lógica própria (o motor de diagnóstico e o Termômetro).
- [ ] Cada escolha de tecnologia vira um ADR em [`decisoes/`](../decisoes/README.md).

## Como editar os diagramas

Os diagramas são gerados por um script, [`tools/diagramas.py`](../../tools/diagramas.py). Para mudar um deles, edite a seção do diagrama no script e rode:

```bash
python3 tools/diagramas.py
```

Os SVG saem em `docs/arquitetura/img/`, e a página [`interativo.html`](interativo.html) os carrega dessa pasta. As cores ficam num bloco só, no início do script. Decisões em [ADR-0004](../decisoes/ADR-0004-diagramas-c4-em-svg.md) (SVG gerado por script) e [ADR-0005](../decisoes/ADR-0005-cores-da-identidade-do-app.md) (cores do app).
