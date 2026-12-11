# Arquitetura · Modelo C4

[← Documentação](../README.md)

Usamos o [modelo C4](https://c4model.com/), de Simon Brown, para desenhar a arquitetura em níveis de zoom:

| Nível | O que mostra | Situação |
|---|---|---|
| 1 · Contexto | O sistema, quem usa e com quais sistemas externos ele conversa | ✅ MVP Mágico de Oz · 🟡 App (hipótese) |
| 2 · Containers | As partes que guardam dados ou executam algo dentro do sistema | ✅ MVP Mágico de Oz · ⏸️ App (depois da semana 5 do MVP) |
| 3 · Componentes | O miolo de cada container | ⏸️ Depois do MVP |

Os diagramas são escritos em [Mermaid](https://mermaid.js.org/), que o GitHub mostra direto na página. Usamos `flowchart` com as cores e a legenda do C4, porque o tipo `C4Context` do Mermaid ainda é experimental. Decisão em [ADR-0003](../decisoes/ADR-0003-c4-em-mermaid.md).

## Por que o MVP vem primeiro

O SkySpell segue a ordem do curso: **problema antes da solução, validar antes de construir**. Antes de qualquer software, vem um MVP Mágico de Oz: o aluno vive a experiência do SkySpell, mas o trabalho por trás é feito à mão ([ADR-0001](../decisoes/ADR-0001-mvp-magico-de-oz-antes-do-app.md)). Por isso o sistema que existe hoje, e que desenhamos em detalhe, é o do MVP.

A arquitetura do app só é desenhada depois da decisão da semana 5 do MVP (seguir, ajustar ou parar). Até lá, o app aparece só no nível 1, como hipótese.

## Legenda

```mermaid
flowchart LR
  P["👤 Pessoa"]:::person
  S["Sistema em foco"]:::system
  C["Container"]:::container
  E["Sistema externo"]:::external
  H["Hipótese (ainda não decidido)"]:::hypothesis
  classDef person fill:#08427b,stroke:#052e56,color:#fff
  classDef system fill:#1168bd,stroke:#0b4884,color:#fff
  classDef container fill:#438dd5,stroke:#2e6295,color:#fff
  classDef external fill:#999999,stroke:#6b6b6b,color:#fff
  classDef hypothesis fill:#ffffff,stroke:#1168bd,color:#1168bd,stroke-dasharray:5 5
```

---

## Nível 1 · Contexto do MVP Mágico de Oz

Quem participa e com o que o MVP conversa. Não há app: o canal é o WhatsApp e a operação é manual.

```mermaid
flowchart TB
  aluno["👤 Aluno<br/><small>Adulto brasileiro que quer entender o que ouve<br/>e escrever em inglês sem travar</small>"]:::person
  time["👤 Time SkySpell<br/><small>Prepara as sessões, corrige cada ditado,<br/>classifica os erros e mede os KRs</small>"]:::person

  mvp["SkySpell · MVP Mágico de Oz<br/><small>4 semanas, 3 sessões por semana de 7 a 10 min:<br/>check-in de memória, ditado, correção com o porquê<br/>do erro e Termômetro</small>"]:::system

  whats["WhatsApp<br/><small>Canal das sessões: áudios, respostas<br/>escritas e fotos do ditado</small>"]:::external
  tts["Azure AI Speech<br/><small>Audio Content Creation: gera os áudios<br/>das frases em velocidade normal e devagar</small>"]:::external

  aluno -- "Faz as sessões e responde ao Termômetro" --> whats
  whats -- "Entrega áudios e correções" --> aluno
  time -- "Opera as sessões e registra os resultados" --> mvp
  mvp -- "Envia áudios, correções e a próxima tarefa" --> whats
  time -- "Gera os áudios das frases autorais" --> tts
  tts -- "Arquivos de áudio" --> mvp

  classDef person fill:#08427b,stroke:#052e56,color:#fff
  classDef system fill:#1168bd,stroke:#0b4884,color:#fff
  classDef external fill:#999999,stroke:#6b6b6b,color:#fff
```

> **[validar]** O fornecedor de áudio (Azure AI Speech) foi a preferência registrada em 04/12/2026, mas a decisão ainda não foi aprovada. Se mudar, só esta caixa muda.

## Nível 2 · Containers do MVP Mágico de Oz

As partes do MVP. Nenhuma é software próprio: são documentos, arquivos e uma planilha. Os números mostram a ordem do fluxo.

```mermaid
flowchart LR
  aluno["👤 Aluno"]:::person
  whats["WhatsApp<br/><small>Canal das sessões</small>"]:::external
  time["👤 Time SkySpell"]:::person
  tts["Azure AI Speech<br/><small>Audio Content Creation</small>"]:::external

  subgraph mvp ["SkySpell · MVP Mágico de Oz"]
    roteiro["Roteiro das sessões<br/><small>Documento · frases autorais das 4 semanas<br/>e a ordem de cada sessão</small>"]:::container
    audios["Biblioteca de áudios<br/><small>Arquivos · cada frase em velocidade<br/>normal e devagar</small>"]:::container
    regras["Regras de diagnóstico e Termômetro<br/><small>Documento · 3 tipos de erro: Ouvido,<br/>Português e Juntou</small>"]:::container
    planilha["Planilha do MVP<br/><small>Uma linha por palavra ditada: erro, Termômetro,<br/>revisões D+1 a D+30 e os KRs</small>"]:::container
  end

  aluno <-- "1 · Ouve, escreve o ditado<br/>e responde ao Termômetro" --> whats
  whats <-- "2 · Áudios, correções<br/>e respostas" --> time
  time -- "3 · Escreve as frases" --> roteiro
  roteiro -- "4 · Texto das frases" --> tts
  tts -- "5 · Exporta os MP3" --> audios
  time -- "6 · Classifica cada erro" --> regras
  time -- "7 · Registra os resultados" --> planilha
  planilha -- "8 · Caderno de Erros para<br/>o próximo check-in" --> roteiro

  classDef person fill:#08427b,stroke:#052e56,color:#fff
  classDef container fill:#438dd5,stroke:#2e6295,color:#fff
  classDef external fill:#999999,stroke:#6b6b6b,color:#fff
  style mvp fill:#f4f8fc,stroke:#1168bd,stroke-dasharray:6 4,color:#0b4884
```

| Container | O que guarda | Quem escreve | Onde fica | Dados pessoais? |
|---|---|---|---|---|
| Roteiro das sessões | Frases autorais e a ordem da sessão | Time | Este repositório (`discovery/`) | Não |
| Regras de diagnóstico e Termômetro | Tipos de erro e regras de ajuste | Time | Este repositório ([02 · Solução](../02-solucao-e-diferenciais.md)) | Não |
| Biblioteca de áudios | MP3 das frases | Time, com a Azure | Fora do repositório (arquivos pesados) **[validar onde]** | Não |
| Planilha do MVP | Respostas e resultados de cada aluno | Time | **Fora deste repositório**, com acesso restrito ao time | **Sim**: nunca entra aqui |

## Nível 1 · Contexto do app (hipótese)

Visão do app **depois** do MVP, só com o que já está registrado nas decisões e na Matriz CSD. Tudo aqui é hipótese até a decisão da semana 5.

```mermaid
flowchart TB
  aluno["👤 Aluno"]:::person

  app["SkySpell · App<br/><small>PWA instalável pelo navegador: ditado com diagnóstico,<br/>Termômetro, Caderno de Erros e evolução real</small>"]:::hypothesis

  speech["Azure AI Speech<br/><small>Áudio das frases e avaliação de pronúncia<br/>por fonema (depois do MVP)</small>"]:::external
  llm["Modelo de linguagem (LLM)<br/><small>Fornecedor e custo por aluno em aberto (D4)</small>"]:::hypothesis
  push["Serviço de notificação do navegador<br/><small>Lembretes de revisão D+7 e D+30</small>"]:::external

  aluno -- "Estuda pelo navegador ou pela Tela de Início" --> app
  app -- "Pede áudio e avaliação de pronúncia" --> speech
  app -. "Hipótese: explicações e ajuste da próxima tarefa" .-> llm
  app -- "Agenda lembretes" --> push
  push -- "Notifica" --> aluno

  classDef person fill:#08427b,stroke:#052e56,color:#fff
  classDef external fill:#999999,stroke:#6b6b6b,color:#fff
  classDef hypothesis fill:#ffffff,stroke:#1168bd,color:#1168bd,stroke-dasharray:5 5
```

O que já está decidido para o app:

- **PWA antes das lojas** ([ADR-0002](../decisoes/ADR-0002-pwa-antes-das-lojas.md)).
- **No iPhone, a notificação só funciona com o app adicionado à Tela de Início.** O onboarding precisa ensinar esse passo. Fonte: [WebKit, Web Push no iOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/).
- **Avaliação de pronúncia por fonema fica para depois do MVP**, com Azure Pronunciation Assessment.

## Próximos passos da arquitetura

- [ ] Decidir onde ficam os áudios do MVP e quem tem acesso à planilha.
- [ ] Depois da semana 5 do MVP: nível 2 do app (front-end PWA, back-end, banco, integrações).
- [ ] Depois do nível 2: nível 3 dos containers que tiverem lógica própria (o motor de diagnóstico e o Termômetro).
- [ ] Cada escolha de tecnologia vira um ADR em [`decisoes/`](../decisoes/README.md).
