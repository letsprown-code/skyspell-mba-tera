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

![O caminho do projeto: Discovery, MVP Mágico de Oz, decisão da semana 5, app PWA e lojas](assets/caminho-do-projeto.svg)

Na decisão da semana 5, **ajustar** volta ao MVP e **parar** volta ao Discovery para rever o problema.

O mesmo caminho no formato **Now / Next / Later**, que é o que a Tera pede:

| | O que entra | Depende de |
|---|---|---|
| **Now** (agora) | Entrevistas do Discovery, MVP Mágico de Oz pelo WhatsApp e a decisão da semana 5 | Nada: é a etapa atual |
| **Next** (depois, se a decisão for seguir) | App PWA com ditado, diagnóstico do erro, Termômetro e Caderno de Erros; os níveis 2 e 3 da [arquitetura](arquitetura/README.md) | Decisão "seguir" na semana 5 |
| **Later** (mais adiante) | Lojas de apps, avaliação de pronúncia por fonema e explicações com modelo de linguagem (D4) | App PWA em uso e custo por aluno conhecido |

## Onde estamos (16/12/2026)

**✅ Já feito**

- **Tema e grupo fechados** (11/12): SkySpell, case Edtech, 7 pessoas.
- **Rascunho dos três atos** do One Pager: [Ato I](01-contexto-e-oportunidade.md), [Ato II](02-solucao-e-diferenciais.md) e este Ato III.
- **Arquitetura** do MVP no modelo C4 e **5 ADRs** ([decisões](decisoes/README.md)).
- **Discovery preparado:** [Matriz CSD](../discovery/matriz-csd.md) e [roteiro de entrevista](../discovery/roteiro-de-entrevista.md).
- **Design:** identidade visual e [protótipo navegável](../design/prototipo/README.md).
- **Regras do projeto da Tera** reunidas pelo grupo, para conferir cada ato contra os critérios da banca.
- **Calendário do curso** ligado ao roadmap (seção abaixo).

**🟡 Em andamento:** entrevistas do Discovery (ainda não começaram) e preparação do MVP Mágico de Oz.

## Próximos passos

O trabalho que falta está em [pendências](../discovery/em-aberto.md) (EA-01 a EA-14). Proposta: dividir em **quatro frentes**, cada uma com uma ou duas pessoas. **[validar com o grupo]**

| Frente | O que fazer | Pendências | Para quando | Quem |
|---|---|---|---|---|
| **1 · Entrevistas** | Escolher e marcar as 4 primeiras pessoas, entrevistar, escrever a síntese de cada entrevista e reforçar com fontes primárias as reclamações sobre os concorrentes | EA-01, EA-09 | Antes da Mentoria 01 (17/02) | A definir |
| **2 · Preparar o MVP** | Escrever as frases autorais, decidir de onde vêm os áudios, montar a planilha e o acesso a ela, escrever o aviso de consentimento e dividir a correção dos ditados | EA-02, EA-03, EA-04, EA-05, EA-10 | Antes de começar o MVP, que leva cerca de 6 semanas e precisa terminar antes da Mentoria 04 | A definir |
| **3 · Ato I** | Escolher o slogan e atualizar o tamanho do mercado com dados mais recentes | EA-11, EA-12 | Antes da Mentoria 01 (17/02) | A definir |
| **4 · Negócio** | Responder quem paga, quanto e como cobrar; aprovar as metas dos KRs; definir o mecanismo contra a tradução mental; conferir os exemplos de erro do pitch. Mais adiante: SOM, CAC, LTV e MRR | EA-13, EA-06, EA-07, EA-08; depois EA-14 | Mentorias 03 a 05 | A definir |

**Coordenação e repositório:** Letícia. O grupo trabalha na pasta compartilhada do projeto, e o que for decidido entra aqui.

## O roadmap no calendário do curso

O projeto passa por **seis mentorias coletivas** e termina no **Demoday**. Cada mentoria olha um ato do One Pager, então o roadmap do produto precisa chegar a cada uma com o material certo.

| Marco do curso | Data | O que a mentoria vai cobrar | O que levamos | Etapa do produto **[validar]** |
|---|---|---|---|---|
| Encontro "Projeto: Aplicação prática de competências" | 13/01 | Apresentação do projeto do curso | — | Now: entrevistas |
| **Mentoria 01** · Ato I: problema, contexto e oportunidade | 17/02 | Problema real e delimitado, evidências, suposições ainda não testadas | [Ato I](01-contexto-e-oportunidade.md) e [Matriz CSD](../discovery/matriz-csd.md) | Now: entrevistas |
| **Mentoria 02** · Ato I: validação e profundidade | a definir pela Tera | Aprendizados das entrevistas, personas com dados, alternativas que o público já usa | Síntese das entrevistas | Now: entrevistas concluídas, MVP começando |
| **Mentoria 03** · Ato II: proposta de valor e modelo de negócio | a definir pela Tera | Como a solução responde ao problema validado, diferenciais, monetização coerente com o público | [Ato II](02-solucao-e-diferenciais.md) | Now: MVP em andamento |
| **Mentoria 04** · Ato II: validação, viabilidade e diferenciais | a definir pela Tera | Protótipo ou experiência testada com pessoas reais, feedbacks incorporados | Resultado do MVP (KR1 a KR4) e [protótipo](../design/prototipo/README.md) | Now: decisão da semana 5 |
| **Mentoria 05** · Ato III: roadmap, crescimento e métricas | a definir pela Tera | O que entra no MVP e o que fica para depois, critérios de prioridade, canais, KPIs | Este Ato III atualizado | Next, se a decisão for seguir |
| **Mentoria 06** · ensaio do pitch | a definir pela Tera | História coerente entre os três atos | Pitch | — |
| **Demoday** | a definir pela Tera | Banca com especialistas | One Pager (cerca de 3 páginas) e apresentação de **8 minutos + 4 de perguntas** | — |

**Ponto de atenção:** o MVP Mágico de Oz dura cerca de **6 semanas** (semana 0 a semana 5) e a Mentoria 04 espera ver testes com usuários. Por isso o MVP precisa começar a tempo de terminar antes dela. Quando a Tera divulgar as datas, ajustamos o início do MVP. **[validar]**

Fonte: aulas "Introdução ao Projeto", "Mentorias Coletivas de Projeto" e "Perguntas Frequentes sobre o Projeto" da Tera. Datas conferidas na plataforma; as que faltam serão divulgadas pela facilitação da turma.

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

![Uma sessão: check-in de memória, ditado, correção com o porquê do erro e Termômetro](assets/uma-sessao.svg)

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

## Métricas financeiras (CAC, LTV, MRR)

A Tera pede projeção financeira no Ato III, trabalhada na Mentoria 05. Os números dependem do preço e dos canais, então hoje ficam só as definições e o que vai alimentar cada uma.

| Métrica | O que mede | O que alimenta |
|---|---|---|
| **CAC** (custo de aquisição de cliente) | Quanto se gasta, em média, para conquistar um aluno pagante | Canais de aquisição, depois da validação |
| **LTV** (valor do cliente no tempo) | Quanto um aluno paga, em média, enquanto fica no SkySpell | Preço (D1) e tempo de permanência; o uso medido no KR3 dá a primeira pista |
| **MRR** (receita recorrente mensal) | Quanto entra por mês com as assinaturas ativas | Preço (D1) e número de alunos pagantes |

A conta que importa é **LTV maior que CAC**, com folga. Até a semana 5, a única evidência de que há negócio é o **KR4** (quem aceita pagar para continuar). **[validar]**
