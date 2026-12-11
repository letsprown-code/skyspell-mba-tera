# Ato III · Roadmap e crescimento

[← Documentação](README.md) · Terceiro ato do One Pager da Tera: como vamos validar, medir e crescer.

## A ordem do trabalho

**Problema antes da solução, mercado antes do produto, validar antes de crescer.** Não é uma linha reta: dá para voltar uma etapa.

| Etapa | Pirâmide de Olsen | Passos de Blank | Situação |
|---|---|---|---|
| Cliente-alvo | Target customer | Customer Discovery | ✅ Definido: adulto brasileiro |
| Necessidades mal atendidas | Underserved needs | Customer Discovery | 🟡 **Etapa atual:** entrevistas e MVP Mágico de Oz |
| Proposta de valor, funcionalidades, experiência | Value proposition, feature set, UX | Customer Discovery e Validation | ⬜ Hipóteses: diagnóstico, Termômetro, evolução real |
| Vender e crescer (GTM, preço, aquisição) | — | Customer Creation e Company Building | ⬜ Só depois da validação |

Depois que o app existir, descobrir e construir andam juntos (dual-track).

Fontes: Dan Olsen, *The Lean Product Playbook* ([Mind the Product](https://www.mindtheproduct.com/the-playbook-for-achieving-product-market-fit/)); Steve Blank, *The Four Steps to the Epiphany* ([capítulo 2, PDF](https://www.cs.princeton.edu/courses/archive/spring19/cos448/four_steps_chapter_2.pdf)); Design Council, [Double Diamond](https://designcouncil.org.uk/resources/framework-for-innovation); Jeff Patton, [dual-track](https://jpattonassociates.com/dual-track-development/).

## Roadmap

```mermaid
flowchart LR
  A["1 · Discovery<br/><small>Entrevistas: 4 pessoas,<br/>depois mais 4</small>"]:::now
  B["2 · MVP Mágico de Oz<br/><small>4 semanas no WhatsApp,<br/>correção à mão</small>"]:::next
  C{"3 · Decisão da semana 5<br/><small>Seguir, ajustar ou parar</small>"}:::gate
  D["4 · App PWA<br/><small>Primeira versão,<br/>sem lojas</small>"]:::later
  E["5 · Lojas de apps<br/><small>Depois do PWA</small>"]:::later
  A --> B --> C
  C -- "seguir" --> D --> E
  C -- "ajustar" --> B
  C -- "parar" --> F["Rever o problema<br/><small>Volta ao Discovery</small>"]:::gate
  F -.-> A
  classDef now fill:#1168bd,stroke:#0b4884,color:#fff
  classDef next fill:#438dd5,stroke:#2e6295,color:#fff
  classDef gate fill:#fff4d6,stroke:#b38600,color:#6b5000
  classDef later fill:#ffffff,stroke:#1168bd,color:#1168bd,stroke-dasharray:5 5
```

## MVP Mágico de Oz

Um MVP **manual**: a pessoa vive a experiência do SkySpell, mas o trabalho por trás é feito pelo time. Não tem app; tem WhatsApp, áudios e uma planilha. Arquitetura em [arquitetura/](arquitetura/README.md).

**A pergunta que ele responde:** quem recebe o porquê do erro e tarefas ajustadas pelo Termômetro escreve certo, 7 dias depois, mais palavras do que escreveria sem isso?

| Fase | Quando | O que acontece |
|---|---|---|
| 0 · Preparação | Semana 0 | Frases autorais, áudios, planilha, convite |
| 1 · Discovery | Semana 0 | Entrevista de 20 a 30 min com cada pessoa |
| 2 · Dia 1 | Começo da semana 1 | Sondagem: contexto, leitura gravada de 5 frases, 1 ditado |
| 3 · Sessões | Semanas 1 a 4 | 3 sessões por semana, de 7 a 10 minutos |
| 4 · Dia 30 | Fim da semana 4 | Refaz a sondagem: Dia 1 × Dia 30, na própria voz |
| 5 · Conclusão | Semana 5 | OKR medido e decisão: seguir, ajustar ou parar |

Uma sessão:

1. **Check-in de memória (1 min):** 3 palavras do Caderno de Erros em áudio; a pessoa escreve.
2. **Ditado (4 min):** um áudio normal e um devagar, com 2 frases curtas, escritas com o corretor do celular desligado.
3. **Correção (até 1 dia depois):** o time classifica cada erro e responde com o tipo e o porquê.
4. **Termômetro (30 s):** "Fácil, moderado ou difícil? Onde travou?"

## North Star

**Palavras consolidadas por aluno por semana:** palavras que a pessoa errou no ditado e que, 7 dias depois, escreve certo sozinha. Mede aprendizado, não tempo de tela.

| Indicador de apoio | Tipo | O que mostra |
|---|---|---|
| Sessões feitas por semana | Lead | Se a pessoa está usando |
| Repetições do áudio antes de escrever | Lead | Autonomia auditiva |
| Coerência do Termômetro | Lead | Se o que a pessoa sente bate com o que ela acerta |
| Consolidação em D+30 | Lag | Se o aprendizado fica |
| Quem aceita pagar para continuar | Lag | Se há negócio |

## OKR da etapa

**Objetivo:** provar, até o fim do MVP Mágico de Oz, que o ditado com o porquê do erro e o Termômetro fazem um adulto escrever certo o que errou.

| KR | Meta | Como medir |
|---|---|---|
| KR1 · Consolidação em D+7 | 60% das palavras erradas escritas certo em D+7 **[validar]** | Planilha do MVP |
| KR2 · Diferença do método | Palavras com diagnóstico consolidam pelo menos 15 pontos a mais do que as palavras só com "certo/errado" **[validar]** | Comparação dentro da mesma pessoa |
| KR3 · Uso | 6 de 8 pessoas fazem 3 sessões por semana durante 3 semanas **[validar]** | Planilha |
| KR4 · Valor percebido | 3 de 8 aceitam pagar um valor simbólico para continuar **[validar]** | Pergunta no fim da semana 4 |

**Se der errado:** se o KR1 ficar abaixo de 40% ou o KR2 não mostrar diferença, o diferencial não se provou, e revemos o diagnóstico antes de desenhar qualquer tela. **[validar]**

> Os números marcados **[validar]** são pontos de partida, não metas fechadas.

## Crescimento

Preço, canais e aquisição entram **só depois da validação**, como manda a ordem acima. Até lá, ficam registrados como dúvidas na [Matriz CSD](../discovery/matriz-csd.md).
