# Decisões

[← Documentação](../README.md)

Registro das decisões do produto. **O que não está aqui não foi decidido.** Uma decisão nova que muda uma antiga diz qual ela substitui; a antiga fica na tabela, para manter o histórico.

Decisões de arquitetura ou de tecnologia também ganham um **ADR** (Architecture Decision Record), no formato de [Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): contexto, decisão e consequências.

## ADRs

| # | Título | Situação |
|---|---|---|
| [ADR-0001](ADR-0001-mvp-magico-de-oz-antes-do-app.md) | MVP Mágico de Oz antes do app | Aceito |
| [ADR-0002](ADR-0002-pwa-antes-das-lojas.md) | PWA antes das lojas | Aceito |
| [ADR-0003](ADR-0003-c4-em-mermaid.md) | Arquitetura em C4, escrita em Mermaid | Aceito; itens 3 e 4 substituídos pelo ADR-0004 |
| [ADR-0004](ADR-0004-diagramas-c4-em-svg.md) | Diagramas C4 em SVG, gerados por script | Aceito; cores do item 1 atualizadas pelo ADR-0005 |
| [ADR-0005](ADR-0005-cores-da-identidade-do-app.md) | Diagramas e ilustrações com as cores do app | Aceito |

## Registro de decisões

| Data | Decisão | Por quê |
|---|---|---|
| 25/11/2026 | O método é inspirado na alfabetização: do pequeno ao grande, com ditado | Base do produto |
| 28/11/2026 | App para qualquer língua; o MVP é em inglês e o espanhol vem depois | Documentação do produto |
| 28/11/2026 | O avanço é medido por resultado real; as horas de estudo viram previsão | Princípio "medir resultado" |
| 28/11/2026 | O Termômetro é um diferencial central | Adaptar também ao que a pessoa sente |
| 03/12/2026 | **Dar um passo atrás:** o protótipo pausa e, antes do app, vem um MVP Mágico de Oz | [ADR-0001](ADR-0001-mvp-magico-de-oz-antes-do-app.md) |
| 03/12/2026 | Público: **adulto brasileiro**. Curso, vaga no exterior, prova e viagem são motivos da mesma pessoa | Decisão da fundadora |
| 03/12/2026 | Discovery com 4 pessoas agora e mais 4 depois | Decisão da fundadora |
| 03/12/2026 | Nome do app: **SkySpell**; personagem: **a Sky** (uma nuvem-robô) | Decisão da fundadora |
| 09/12/2026 | O SkySpell é um app **"vivo"**: o feedback de quem estuda ajusta a próxima tarefa, o conteúdo e a ferramenta | Confirma as premissas de 25 e 28/11 |
| 09/12/2026 | Não descrever o SkySpell como "app de inglês pelo som" | O som é parte do método, não a motivação |
| 11/12/2026 | O SkySpell é o tema do projeto do grupo no MBA da Tera (case Edtech) | Projeto que o grupo consegue implementar de verdade |
| 11/12/2026 | **Diferenciais revistos:** "se adapta ao aluno" e "explica o erro", sozinhos, não diferenciam | [02 · Solução e diferenciais](../02-solucao-e-diferenciais.md) |
| 11/12/2026 | **PWA antes das lojas** | [ADR-0002](ADR-0002-pwa-antes-das-lojas.md) |
| 11/12/2026 | Este repositório público é a **versão oficial do produto** no projeto do MBA | Uma fonte só, sem versões desatualizadas |
| 11/12/2026 | Arquitetura em C4, níveis 1 e 2 agora; nível 3 depois do MVP | [ADR-0003](ADR-0003-c4-em-mermaid.md) |
| 11/12/2026 | Diagramas C4 em SVG com raias no fluxo dinâmico, no lugar do Mermaid. Substitui os itens 3 e 4 do ADR-0003 | [ADR-0004](ADR-0004-diagramas-c4-em-svg.md) |
| 11/12/2026 | Diagramas e ilustrações usam as cores do app (Let's Code Design System), com cinza no lugar do preto | [ADR-0005](ADR-0005-cores-da-identidade-do-app.md) |
