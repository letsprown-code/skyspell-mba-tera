# SkySpell · Fundamentação científica e técnicas

[← Discovery](README.md)

Atualizado em 17/12/2026 · Letícia Santana (com apoio do Claude)

## Resumo

A base científica do SkySpell é a pesquisa sobre aquisição de segunda língua, percepção da fala, memória e sistemas de ensino adaptativos, não Montessori. Este rascunho liga cada referência a um pilar do Ato II e a uma técnica que o app pode usar, com o limite de cada uma.

As referências sustentam **hipóteses**. Nenhuma delas comprova o resultado do SkySpell, que só o Discovery e o MVP podem testar.

**Público dos estudos:** a base dá preferência a pesquisas feitas com adultos, como universitários, adultos aprendendo inglês e voluntários adultos. Quando uma fonte trata de crianças, o documento avisa, como no caso de Flavell (1979) e da Política Nacional de Alfabetização.

**Status:** em pesquisa (Discovery). É a fundamentação que o grupo usa para defender as técnicas do SkySpell, e ainda pode mudar com as entrevistas e o MVP. Critério: só fontes acadêmicas, com link aberto e conferido.

**Cópia para comentar:** [Google Doc na pasta do grupo no Drive](https://docs.google.com/document/d/1Toyhqa22fmBUcQnF_6W6lNQbYr4hoKF7rkTw5DowRiQ/edit). Se houver diferença, esta versão no GitHub prevalece.

## Montessori: uma sugestão que foi aprofundada

O método do SkySpell é inspirado na **alfabetização** (do som à frase, com ditado), como diz o Ato II. Montessori entrou desde o início como uma sugestão a validar, nunca como decisão, e por isso não está no repositório. Esta pesquisa é o aprofundamento dessa sugestão, e a conclusão é que ela não se sustenta para adultos.

- Montessori descreveu quatro planos de desenvolvimento que vão até os 24 anos, mas os períodos sensíveis se concentram na primeira infância.
- O estudo mais citado com adultos ([Lillard et al., 2021](https://pubmed.ncbi.nlm.nih.gov/34899465/)) é uma pesquisa com 1.905 adultos que frequentaram Montessori **quando crianças**. Mede bem-estar, não aprendizado de adultos, e os autores admitem que efeitos de seleção podem explicar o resultado.
- A [revisão da SciELO (Brandão e Martín, 2012)](https://www.scielo.br/j/rgenf/a/5Cw57rh7cSt8fxqnKdNMGNg/?lang=pt) trata de idosos com demência.

Nenhuma das duas sustenta o uso do método para adultos saudáveis aprendendo inglês. O que o grupo associa a Montessori (autonomia, controle do erro, do concreto ao abstrato) tem base própria nas referências abaixo.

## Revisão das referências indicadas pelo Google

Das referências indicadas, 3 ficam como estão (Cepeda entra no lugar de Ebbinghaus), 7 ficam com ressalva e 3 grupos saem da base científica.

| Referência | Veredito | Motivo |
| --- | --- | --- |
| Selinker (1972), interlíngua | Manter | Explica a transferência da língua materna, base do “erro de quem pensa em português” |
| Nation (2007), Four Strands | Manter | Princípio de planejamento: equilibrar input, output, foco na língua e fluência. É recomendação, não prova |
| Roediger e Karpicke (2006), efeito de testagem | Manter com ressalva | Testar a memória retém mais que reler. Não compara ditado com múltipla escolha |
| Cepeda et al. (2006), no lugar de Ebbinghaus | Manter | Metanálise sobre espaçamento, mais atual que a curva do esquecimento |
| Krashen (1982), input compreensível | Manter com ressalva | Influente, mas contestado. Serve para dosar o que a pessoa ouve, não para calibrar o Termômetro |
| Sweller (1988), carga cognitiva | Manter com ressalva | O estudo trata de resolução de problemas. Usar só a ideia geral de não sobrecarregar a memória de trabalho |
| Ericsson et al. (1993), prática deliberada | Manter com ressalva | Estudou músicos especialistas. Aplicar a idiomas é analogia |
| Flavell (1979), metacognição | Manter com ressalva | Estudou crianças. Para o Termômetro, Bjork, Dunlosky e Kornell (2013) servem melhor |
| Ye et al. (2022) e FSRS | Manter com ressalva | Opção técnica para o app, depois da decisão da semana 5 |
| Knowles, andragogia | Manter com ressalva | Conjunto de princípios sobre adultos, não estudo experimental |
| Vygotsky, zona de desenvolvimento proximal | Retirar | Conceito diferente do i+1, citado sem fonte |
| Lillard (2021) e SciELO (2012) | Retirar da base | Servem só para mostrar o limite de Montessori |
| Wyner, Kaufmann, Olly Richards | Retirar da base | Divulgadores com produtos comerciais; o grupo decidiu usar só fontes acadêmicas |

## O erro de quem pensa em português

A pesquisa explica dois dos três tipos de erro do Ato II: o de **Ouvido** (o som do inglês é ouvido como um som do português) e o de **Português** (a pessoa ouve certo e escreve com a regra do português).

**Erro de Ouvido: a língua materna filtra o som**

- O [modelo SLM-r de Flege e Bohn (2021)](https://www.cambridge.org/core/books/abs/second-language-speech-learning/revised-speech-learning-model-slmr/7A720FCB65B653B00C766A436908B1A7) diz que um adulto forma uma categoria nova para um som do inglês conforme a distância que percebe do som mais próximo da língua materna e a quantidade e a qualidade do input.
- Brasileiros tendem a juntar os pares \[i ɪ\], \[ɛ æ\] e \[u ʊ\] nas vogais \[i\], \[ɛ\] e \[u\] do português ([estudo na Ilha do Desterro, SciELO](https://scielo.br/j/ides/a/hnQ5msLsspGbn9YJtb5zy7f/?lang=en)).
- O par /æ-ɛ/ está entre os mais difíceis de perceber para brasileiros ([Rosa e Silveira, Ilha do Desterro](https://periodicos.ufsc.br/index.php/desterro/article/download/98089/57889/402313)).
- Vogais mal discriminadas são produzidas como uma só vogal do português ([Rauber, Escudero, Bion e Baptista, 2005](https://www.isca-archive.org/interspeech_2005/rauber05_interspeech.pdf)).
- O treino perceptual já foi testado com brasileiros na UFSC ([tese de Nobre-Oliveira, 2007](https://repositorio.ufsc.br/handle/123456789/90286)).

**Técnica para o app:** organizar o banco de erros por **par de sons que se confundem** (ex.: sheep/ship, bed/bad) e treinar primeiro os pares que o português funde.

**Erro de Português: a escrita da língua materna interfere**

- A escrita (ortografia) pode ajudar ou atrapalhar o aprendizado dos sons de outra língua. O exemplo da revisão é o espanhol: quem vem de uma escrita mais regular espera uma letra para cada som, e o inglês não funciona assim. Estender isso ao português é inferência nossa, a confirmar ([Hayes-Harb e Barrios, 2021](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/216E90B9C2E165FF042E1D4AC80D7D3C/S0261444820000658a.pdf/influence_of_orthography_in_second_language_phonological_acquisition.pdf); [Bassetti, Escudero e Hayes-Harb, 2015](https://wrap.warwick.ac.uk/70893)).

**Técnica para o app:** quando a pessoa escreve “kofi” para coffee, mostrar que ela ouviu certo e ensinar a regra de escrita do inglês, como o Ato II já prevê.

**Pesquisadores brasileiros de referência**

A UFSC concentra boa parte da pesquisa sobre a pronúncia de brasileiros em inglês. Nomes que aparecem nas fontes conferidas, possíveis consultores do grupo (vínculo atual a confirmar):

- Rosane Silveira (UFSC)
- Barbara Oughton Baptista (UFSC)
- Márcia Zimmer e Ubiratã Kickhöfel Alves, coautores com Silveira de [Pronunciation Instruction for Brazilians (2009)](https://cspcontents.s3.eu-west-1.amazonaws.com/master/samples/978-1-4438-0346-5-sample.pdf), que tem um capítulo sobre transferência do português para o inglês americano

## Ditado e percepção auditiva

O ditado junta ouvir, separar as palavras e escrever numa tarefa só. Por isso ele serve como exercício e como diagnóstico, que é o papel que o SkySpell dá a ele.

- **Ditado como medida.** Oller defendeu nos anos 1970 o ditado como medida de proficiência geral ([Oller, 1971, English Language Teaching 25(3)](https://cvc.cervantes.es/Ensenanza/Biblioteca_Ele/asele/pdf/01/01_0033.pdf)). A aceitação do ditado foi cíclica, e críticos o chamaram de impreciso ([revisão da Universidade de Hiroshima](https://ir.lib.hiroshima-u.ac.jp/33331/files/26708)). Conclusão para o SkySpell: a classificação do erro em Ouvido, Português e Juntou precisa ser testada no MVP, não presumida.
- **Separar palavras na fala corrida (erro “Juntou”).** John Field trata a escuta como uma habilidade a ser ensinada e mostra que a dificuldade de identificar palavras na fala corrida é uma causa central de não entender ([Field, 2008, Listening in the Language Classroom](https://www.cambridge.org/core/books/listening-in-the-language-classroom/2119E4D62387E5A3B43B0A95E0BBAABE)). Ele propõe diagnosticar o problema de baixo nível e dar exercícios simples para cada causa, que é a lógica do diagnóstico do SkySpell.
- **Treino com muitas vozes (HVPT).** O treino fonético de alta variabilidade usa o mesmo som dito por várias vozes, em contextos diferentes, com feedback a cada item. É considerado o tipo de treino com mais apoio empírico na área ([Uchihara, Karas e Thomson, metanálise de 79 estudos](https://www.cambridge.org/core/product/6ABB8C1F32D88D53EA8D05A4565E76F6/core-reader)). Outra metanálise, com 31 estudos, encontrou ganhos também na produção ([Uchihara, Karas e Thomson, 2024](https://www.cambridge.org/core/product/E38D8F5CE65DC708137B0E95F97C6BC7)). Ressalva: o benefício de várias vozes contra uma voz só ainda tem resultados mistos ([Zhang et al., 2021, JSLHR](https://pubs.asha.org/doi/10.1044/2021_JSLHR-21-00181)).

**Técnicas para o app:**

1. Gravar cada item do ditado em várias vozes e sotaques, além das versões normal e devagar que o Ato II já prevê.
2. Dar feedback item a item (palavra por palavra), e não só no fim da frase.
3. Quando o erro for “Juntou”, mostrar a frase com a fronteira de cada palavra marcada e repetir só o trecho difícil.

## Termômetro, retenção e evolução real

A pesquisa sobre memória sustenta as duas outras hipóteses: as pessoas julgam mal o próprio aprendizado (base do Termômetro), e lembrar dias depois exige revisão espaçada com tentativa de lembrar (base da Evolução real).

**O Termômetro corrige a ilusão de competência**

- A sensação de que algo foi fácil não garante que foi aprendido. Estudantes caem em “ilusões de competência” e escolhem estratégias ruins por isso ([Bjork, Dunlosky e Kornell, 2013, Annual Review of Psychology](https://pubmed.ncbi.nlm.nih.gov/23020639/)).
- Estudantes subestimam o benefício de se testar em comparação com reler ([revisão no PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10381660)).

**Técnica para o app:** cruzar o “fácil, moderado ou difícil, e por quê” com o acerto real, como o Ato II prevê. Quando a pessoa diz “fácil” e erra, o app mostra a diferença e traz o ponto de volta logo. Segundo o Ato II, o Anki pergunta se foi difícil, mas nenhum concorrente analisado pergunta o motivo e cruza com o diagnóstico.

**A Evolução real mede retenção, não ofensiva**

- Tentar lembrar retém mais que reler ([Roediger e Karpicke, 2006](https://pubmed.ncbi.nlm.nih.gov/16507066/)). O ditado é uma tentativa de lembrar, por isso serve também como revisão.
- Uma metanálise com 839 medições em 317 experimentos mostrou que o melhor intervalo entre revisões aumenta quanto mais tempo se quer lembrar ([Cepeda et al., 2006](https://pubmed.ncbi.nlm.nih.gov/16719566/)).
- O Duolingo publicou um modelo que prevê quando cada palavra será esquecida. Ele errou 45% menos que os modelos anteriores e aumentou o engajamento diário em 12% ([Settles e Meeder, 2016](https://aclanthology.org/P16-1174/)). Ou seja: revisão espaçada adaptativa já existe no concorrente e **não é diferencial** sozinha.

**Técnica para o app:** manter a revisão em D+1, D+3 e D+7 no MVP e, para medir em D+30, alargar os intervalos. Um algoritmo como o [FSRS](https://github.com/open-spaced-repetition/free-spaced-repetition-scheduler) ([Ye, Su e Cao, 2022](https://scholar.hit.edu.cn/en/publications/a-stochastic-shortest-path-algorithm-for-optimizing-spaced-repeti/)) fica como opção para o app, depois da semana 5.

## Feedback e sistema adaptativo (o app “vivo”)

Sistemas que acompanham o aluno passo a passo e escolhem o próximo exercício chegam perto do efeito de um tutor humano. Essa é a base científica do app “vivo”.

**Explicar o erro, não só marcar**

- Feedback formativo é a informação dada ao aluno para mudar o que ele pensa ou faz e melhorar o aprendizado. A revisão de Shute termina com diretrizes práticas para escrevê-lo ([Shute, 2008, Review of Educational Research](https://myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf)).
- Uma metanálise com 15 estudos em sala de aula (827 alunos) avaliou a correção de erros em segunda língua ([Lyster e Saito, 2010](https://escholarship.mcgill.ca/downloads/6w924g64b)).
- Para aprender, a pessoa precisa **perceber** a diferença entre o que produziu e o que era o certo ([Schmidt, 1990, hipótese do noticing](https://academic.oup.com/applij/article-abstract/11/2/129/163482)). A hipótese é criticada: revisões posteriores concluem que perceber ajuda, mas pode não ser obrigatório ([Loschky e Harrington, 2013](https://www.k-state.edu/psych/vcl/publications/Loschky_Harrington_2013_A_Cognitive_Neurosci_Approach_to_Studying_the_Role_of_Awareness_in_L2_Learning.pdf)).

**Escolher o próximo exercício**

- O “knowledge tracing” estima o quanto o aluno domina cada habilidade a cada resposta e usa isso para escolher a próxima tarefa ([Corbett e Anderson, 1995](https://link.springer.com/doi/10.1007/BF01099821)).
- Em comparações controladas, sistemas que acompanham cada passo tiveram efeito de 0,76 desvio-padrão, quase igual ao do tutor humano (0,79). Sistemas que só avaliam a resposta final ficaram em 0,31 ([VanLehn, 2011](https://eric.ed.gov/?id=EJ946764); [números na página da Universidade da Pensilvânia](https://learninganalytics.upenn.edu/ryanbaker/ITS2020/topical-wk-1/its-8.html)).
- Uma metanálise de 50 avaliações encontrou ganho mediano de 0,66 desvio-padrão com tutores inteligentes ([Kulik e Fletcher, 2016](https://apps.dtic.mil/sti/pdfs/AD1030353.pdf)).

**Técnicas para o app:**

1. Comparar lado a lado o que a pessoa escreveu e o que foi dito, para ela perceber a diferença.
2. Explicar a causa em português, de acordo com o tipo de erro (Ouvido, Português, Juntou).
3. Manter um modelo de domínio por **par de sons × tipo de erro** e escolher o próximo exercício pelo ponto mais fraco.
4. Avaliar cada palavra do ditado, e não só a frase inteira, porque a granularidade do passo é o que aproxima o sistema do tutor.

## Constância sem ofensivas

A constância vem de hábito ligado a um gatilho fixo e de motivação que não depende de prêmio. Isso permite ao SkySpell manter a pessoa estudando sem ofensivas nem pontos.

- **Hábito leva meses e depende de rotina.** Num estudo, 96 voluntários repetiram um comportamento todo dia, sempre no mesmo contexto (ex.: “depois do café”), por 12 semanas. Quem foi mais constante formou o hábito com mais clareza ([Lally et al., 2010](https://repositorio.ispa.pt/entities/publication/fae72a1c-b2b6-4991-9951-5d20b607f688)). O tempo até o comportamento ficar automático variou muito de pessoa para pessoa.
- **Motivação de dentro dura mais que prêmio.** A teoria da autodeterminação identifica três necessidades que sustentam a motivação própria: competência, autonomia e vínculo ([Ryan e Deci, 2000](https://pubmed.ncbi.nlm.nih.gov/11392867/)). A teoria derrubou a ideia de que recompensar é o melhor jeito de fazer as pessoas agirem ([APA](https://www.apa.org/members/content/intrinsic-motivation)).

**Técnicas para o app:**

1. **Competência:** mostrar a prova de evolução (Dia 1 × hoje, palavras que a pessoa ainda escreve certo em D+7). É o que o pilar Evolução real já prevê.
2. **Autonomia:** a pessoa escolhe a duração da sessão e diz pelo Termômetro como se sentiu, e o app respeita.
3. **Hábito:** no primeiro uso, pedir que a pessoa escolha o momento fixo do dia (ex.: no ônibus, depois do almoço) e lembrar só nesse momento.
4. **Sem punição:** perder um dia não zera nada. A pesquisa de Lally mostra que o que pesa é a constância ao longo do tempo, e não a sequência perfeita.

Ressalva: o estudo de Lally tratou de hábitos de saúde (comer, beber, se exercitar), e não de estudo. A aplicação a idiomas é uma hipótese a testar.

## O papel da IA no app “vivo”

A IA torna viável explicar cada erro e gerar o próximo exercício sob medida, mas adaptar a dificuldade já é rotina no Duolingo. O diferencial do SkySpell não é “usar IA”, e sim o que a IA recebe: o diagnóstico do erro de quem pensa em português.

**O que o concorrente já faz**

- O modelo Birdbrain do Duolingo prevê a chance de cada aluno acertar cada exercício e monta a lição na dificuldade certa. Testes A/B mostraram ganho para os alunos ([blog do Duolingo](https://blog.duolingo.com/learning-how-to-help-you-learn-introducing-birdbrain); [IEEE Spectrum](https://spectrum.ieee.org/duolingo)).
- O Duolingo também gera explicações e conteúdo com IA generativa ([apresentação da equipe do Duolingo](https://docs.google.com/presentation/d/1bq-Hd8L6Q4goibrP-wg8D4IFftperZAv/htmlpresent)).

**O que a pesquisa diz sobre feedback gerado por IA**

- Num estudo de 6 semanas com 48 alunos de inglês, quem recebeu feedback de escrita do GPT-4 aprendeu o mesmo que quem recebeu de um tutor humano. Num segundo estudo, os alunos se dividiram quase meio a meio na preferência ([Escalante, Pack e Barrett, 2023](https://link.springer.com/article/10.1186/s41239-023-00425-2)).
- A precisão do ChatGPT em apontar erros cresceu bastante quando o prompt trazia conhecimento específico sobre correção de erros ([Luo et al., 2026, ReCALL](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S095834402510044X)).

Conclusão: a qualidade do feedback da IA depende do conhecimento que entra nela. Para o SkySpell, esse conhecimento é o catálogo de erros de brasileiros (pares de sons e regras de escrita), que um app global não tem.

**Onde o SkySpell se diferencia: adaptar pelo porquê**

O Duolingo adapta por sinais implícitos, como acertar ou errar. O Ato I já registra que ele também explica o erro com IA e que o Anki pergunta se foi fácil ou difícil. Nenhum desses recursos, sozinho, é diferencial. O diferencial é a combinação abaixo, que nenhum concorrente levantado faz junto.

|  | Duolingo | SkySpell (proposta) |
| --- | --- | --- |
| Adapta pelo quê | Acerto ou erro, e a chance de acertar o próximo exercício | O **porquê** do erro: Ouvido, Português ou Juntou |
| Voz da pessoa | Não encontramos uma pergunta sobre o motivo da dificuldade | Termômetro: “como foi, e por quê?”, cruzado com o erro real |
| Para quem | Global, o mesmo caminho em vários idiomas | Erros típicos de quem fala português |
| Exercício central | Vários formatos | Ditado, que revela a causa do erro |
| Progresso | Ofensiva e pontos | O que a pessoa ainda acerta em D+7 e D+30 |

Frase sugerida para o pitch: “Os outros apps adaptam pelo acerto. O SkySpell adapta pelo porquê: o motivo do erro e o que a pessoa sente.”

**O Termômetro como pesquisa de experiência a cada exercício**

O Termômetro funciona como uma pesquisa de experiência do cliente (CX) em miniatura: “como foi?” e, em seguida, “por quê?”. A mesma resposta serve a dois fins, como prevê a premissa 4 do Ato II (ciclo de feedback):

1. **Para a pessoa:** muda o próximo exercício (ensino adaptativo).
2. **Para o produto:** mostra ao time o que está funcionando e o que mudar no conteúdo e no app, seja o retorno positivo ou negativo.

Cuidado: “não encontramos” não significa “não existe”. Confirmar no Discovery, testando os apps concorrentes, antes de usar a tabela no pitch. O relato de quem fez muitos dias de ofensiva sem evoluir precisa de fonte primária com link, como o Ato I já pede.

**Onde a IA entra no SkySpell (proposta)**

1. **Explicar:** a IA recebe o tipo de erro já classificado e escreve a explicação em português, no tom certo para o que a pessoa disse no Termômetro.
2. **Gerar:** cria frases novas com os pares de sons que a pessoa mais erra, para o próximo ditado.
3. **Classificar:** ajuda a separar os erros nas categorias Ouvido, Português e Juntou. Isso precisa ser conferido por pessoas no MVP antes de valer sozinho.
4. **Aprender com o uso:** o motivo dado no Termômetro e o comportamento no exercício (tempo, repetições de áudio, correções) alimentam o modelo de domínio de cada pessoa.

Ressalva: os estudos sobre feedback de IA tratam de redação, não de ditado. Custo por aluno (dúvida D4 do Ato II) e erros da IA precisam entrar no teste.

## Explicar o porquê na tela e mostrar a evolução

Explicar na tela por que o exercício mudou e mostrar o que o sistema sabe da pessoa tem base na pesquisa. O efeito, porém, depende do tom da mensagem e do tamanho do ajuste.

**Explicar o porquê ajuda a pessoa a assumir a tarefa como sua**

- Um experimento mostrou três atitudes que ajudam a pessoa a assumir uma tarefa como dela: dar uma justificativa com sentido, reconhecer os sentimentos de quem faz e oferecer escolha ([Deci, Eghrari, Patrick e Leone, 1994, Journal of Personality](https://www.scilit.net/publications/e554130c207ba521e5fca210da772399)).
- O tom decide o efeito: comunicada com linguagem controladora e sem reconhecer os sentimentos, a justificativa não teve o mesmo resultado ([Jang, 2008, Journal of Educational Psychology](https://selfdeterminationtheory.org/SDT/documents/2008_Jang_JEP.pdf); [Vansteenkiste et al., 2018](https://selfdeterminationtheory.org/wp-content/uploads/2019/07/2018_VansteenkisteHaerensReeve_ExperimentalEd.pdf)).
- **Ressalva:** dizer diretamente “isso é útil para você” prejudicou o desempenho e o interesse de pessoas com pouca confiança. Funcionou melhor quando a própria pessoa escreveu por que aquilo importava para ela ([Canning e Harackiewicz, 2015, “Teach it, don’t preach it”](https://pmc.ncbi.nlm.nih.gov/articles/PMC4610746)).

**Mostrar o que o sistema sabe da pessoa: o “modelo do aluno aberto”**

- Sistemas adaptativos guardam um modelo do que o aluno sabe. O *Open Learner Model* mostra esse modelo ao próprio aluno para estimular a reflexão e o aprendizado autorregulado ([Bull e Kay, 2013](https://research.birmingham.ac.uk/en/publications/open-learner-models-as-drivers-for-metacognitive-processes/)).
- Um estudo mostrou ao aluno o alinhamento entre a confiança que ele declarava e o que o sistema estimava dele. É a mesma lógica do Termômetro. Os autores relatam que incluir autoavaliações simples nesses modelos melhorou o aprendizado ([User Modeling and User-Adapted Interaction, 2020](https://link.springer.com/article/10.1007/s11257-019-09253-4)).
- O Duolingo passou a avisar na tela quando um exercício é difícil, para o aluno entender o que estava acontecendo e por que importava ([blog do Duolingo](https://blog.duolingo.com/duolingo-difficult-exercises)).

**Adaptar estimula, mas em passos pequenos**

- A teoria do *flow* diz que o envolvimento é máximo quando o desafio combina com a habilidade da pessoa ([revisão no PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11289307)).
- **Ressalva:** num jogo de matemática, um ajuste forte de dificuldade reduziu bastante o interesse, e um ajuste pequeno não afetou ([estudo da Universidade de Turku](https://www.utupub.fi/bitstreams/27b714ec-aef2-4aa2-a841-d9a35d89d220/download)). Em outro estudo, o ajuste automático não mudou de forma notável a experiência ([Smeddinck et al., CHI 2016](https://www.cs.mcgill.ca/~jeromew/data/COMP766/CHI2016/p5595-smeddinck.pdf)).

**Técnicas para o app:**

1. **Toda mudança de exercício vem com uma frase de porquê**, curta e ligada ao erro da pessoa. Ex.: “Você escreveu *ship* quando era *sheep*. Vamos treinar esses dois sons.”
2. **Tom de convite, nunca de ordem.** Evitar “você precisa” e “você deve”. Reconhecer o sentimento informado no Termômetro: “Você achou difícil, então vamos em passos menores.”
3. **Dar escolha:** “Quer repetir este som agora ou seguir e revisar amanhã?”
4. **No primeiro uso, a pessoa escreve o próprio motivo** para aprender inglês (viagem, trabalho, séries), e o app usa esse motivo nas mensagens, em vez de dizer por ela por que é útil.
5. **Tela “o que o SkySpell sabe de você”:** os sons que ainda confunde, os que já domina e onde a autoavaliação bateu ou não com o acerto. É o modelo do aluno aberto aplicado ao app “vivo”.
6. **Ajustar a dificuldade em passos pequenos**, nunca saltos grandes de uma sessão para outra.

Ressalva: a maior parte desses estudos foi feita em contexto escolar ou com universitários, e não em apps de idiomas. O texto das mensagens deve ser testado com as pessoas do MVP.

## O que o público pergunta: varredura no YouTube e no Instagram

Os três tipos de erro do SkySpell aparecem com frequência no conteúdo e nos comentários dos canais brasileiros de inglês. A varredura também mostrou quatro dores que o diagnóstico atual não cobre: sílaba tônica, tradução mental, esquecimento e frustração.

**Como foi feito (17/12/2026, com o vidIQ):**

- Busca dos 20 canais brasileiros de inglês mais relevantes no YouTube e de 6 criadores no Instagram.
- Leitura dos vídeos mais vistos de 3 canais grandes: English in Brazil (Carina Fragozo, 2,2 milhões de inscritos), Teacher Elza (1,65 milhão) e Mairo Vergara (3,45 milhões).
- Leitura dos comentários de 2 vídeos: “15 erros de pronúncia mais comuns” (Carina Fragozo) e “Como melhorar o listening” (Mairo Vergara).
- Nenhum nome de quem comentou entra neste documento. Os trechos abaixo são resumos.

**Os três tipos de erro aparecem no que o público consome e pergunta**

| Tipo de erro do SkySpell | O que aparece nos canais | O que aparece nos comentários |
| --- | --- | --- |
| Ouvido (não ouve a diferença) | Shorts da Teacher Elza sobre race e raise (16 milhões de visualizações) e bye, buy e by (4,8 milhões) | Várias pessoas perguntam a diferença entre *sad* e *said*. Outra diz que alguns sons são “um branco” e ela não identifica nem a letra |
| Português (ouve certo, escreve com a regra do português) | Shorts sobre letras mudas, “OA”, “AW” e o “O” com som de “ôu” (2 a 4 milhões cada) | Alguém pergunta como saber quando o “i” soa “ai”. Outro diz que no português a escrita casa com o som e no inglês não. Um terceiro pergunta como ler se não sabe o som que as letras formam |
| Juntou (não separa as palavras) | Short “Quando juntamos palavras no inglês” (1,5 milhão) e “I don’t know” (1,6 milhão) | Uma pessoa entende com legenda e trava sem. Outra explica que nativos falam “I’mina hurry” e indica estudar *connected speech* |

**Dores que o diagnóstico atual não cobre**

| Dor | O que aparece | Ligação com o SkySpell |
| --- | --- | --- |
| Sílaba tônica | Perguntas sobre o apóstrofo dos dicionários e dicas para *vegetable* e *adjective* | Candidata a um quarto tipo de erro, além de “Outro” |
| Tradução mental | Comentário com 34 curtidas: a pessoa conhece todas as palavras, mas precisa traduzir e não acompanha a fala | Confirma o ponto em aberto do Ato II, que ainda não tem mecanismo |
| Esquecimento | “Aprendo as palavras e esqueço facilmente” e queixas de que 10 palavras por dia é demais | Confirma o pilar Evolução real e a revisão espaçada |
| Frustração e desistência | “A frustração é a única coisa que progride”; “faz três anos e não melhoro” | Reforça mostrar prova de evolução e explicar o porquê de cada exercício |

Outros sinais: pessoas já usam o ChatGPT para gerar frases e o Anki para revisar, e um comentário cita um app de ditado. O hábito de usar IA e revisão já existe nesse público, e há concorrência no ditado.

**O que mais dá audiência**

- **Teacher Elza:** cerca de metade dos 50 shorts mais vistos é sobre pronúncia.
- **Carina Fragozo:** os vídeos longos mais vistos são de vocabulário básico (50 palavras mais usadas, 2,6 milhões), inglês para situações de viagem, música e gramática. Os de pronúncia passam de 1 milhão (marcas pronunciadas “errado” e os 15 erros comuns).
- **Mairo Vergara:** listas de vocabulário e vídeos sobre rotina, hábito e método de estudo.
- **Buscas no YouTube no Brasil:** “aprender ingles” tem cerca de 310 mil buscas por mês e “ingles para iniciantes” cerca de 84 mil (estimativa do vidIQ).
- **Instagram:** 6 criadores brasileiros encontrados (de 12 mil a 422 mil seguidores). Os temas deles ainda não foram analisados.

**Limites desta varredura**

- É uma amostra: 3 canais e 2 vídeos de comentários. O índice de comentários do vidIQ em português trouxe pouco material.
- Visualização mede o que o algoritmo distribui, e não só a dúvida do público. Os comentários são o sinal mais direto.
- A busca de perguntas do vidIQ trouxe resultados em espanhol e foi descartada.
- Serve como pista para o roteiro de entrevista do Discovery, e não substitui as entrevistas.

## Criadores populares que ensinam de um jeito alinhado à pesquisa

Quatro criadores grandes ensinam exatamente o que os pilares do SkySpell treinam: Gabriel Borges (fala conectada), Teacher Vitor (relação entre letra e som), Teacher Elza (pronúncia e pares de sons) e Mairo Vergara (frases e revisão). Isso mostra que há público grande para esses temas.

**Critério:** popular (100 mil seguidores ou mais) e conteúdo recente que atende pelo menos dois critérios de alinhamento: som e escrita, pares de sons, fala conectada, explicar o erro, revisão, pragmática, base científica declarada. A conferência foi feita pelos 12 reels mais recentes no Instagram ou pelos 50 vídeos mais vistos no YouTube, em 17/12/2026.

| Criador | Alcance | O que mais ensina | Critérios atendidos | Exemplo |
| --- | --- | --- | --- | --- |
| Gabriel Borges | 608 mil no Instagram; 375 mil no YouTube | Quase todos os reels recentes são sobre palavras que “se juntam” ou “somem” na fala | Fala conectada (erro “Juntou”); explicar o erro | [“3 palavras que parecem uma só”](https://www.instagram.com/reel/Dg-WLkyxU9-/) |
| Teacher Vitor | 221 mil no Instagram | Letras mudas (KN, PN, GH, MB), combinações de letras e seus sons, padrões de vocabulário | Som e escrita (erro “Português”); revisão (“salve para revisar”) | [Letras que desaparecem na pronúncia](https://www.instagram.com/reel/Dg-9qTjoC6S/) |
| Teacher Elza | 1,65 milhão no YouTube | Shorts de pronúncia: pares de sons, homófonos, letras mudas, palavras que se juntam | Pares de sons; som e escrita; fala conectada | [“Bye, buy e by”](https://www.youtube.com/watch?v=uwvOt9a_zW0) |
| Mairo Vergara | 3,45 milhões no YouTube | Rotina e método de estudo, transcrição fonética, escuta | Revisão (frases no Anki); som e escrita | [“Como melhorar o listening”](https://www.youtube.com/watch?v=bPLYOx_aD6o) |
| Carina Fragozo | 2,2 milhões no YouTube; 1,1 milhão no Instagram | Pronúncia, música, expressões; doutora em Linguística | Base científica declarada; som e escrita; explicar o erro | [“15 erros de pronúncia mais comuns”](https://www.youtube.com/watch?v=XRmmKI-L8yA) |
| Inglês com Joaquim | 42 mil no Instagram (abaixo do corte, incluído a pedido) | Formato “❌ errado → ✅ certo” com frases do dia a dia | Pragmática; explicar o erro; transferência do português (“I have 30 years” → “I’m 30”) | [“I want a room” → “Do you have any rooms available?”](https://www.instagram.com/reel/Dg-8lxGuQqq/) |

**Populares, mas pouco alinhados:** Inglês Sem Neura (2 milhões no Instagram) e Teacher dos Famosos (2,1 milhões) têm reels recentes quase só de humor e vida pessoal. Isso indica que entretenimento atrai público, mas não é referência de método.

**O que isso diz para o SkySpell:**

- **A fala conectada tem público.** Um criador de 608 mil seguidores faz quase só isso, o que reforça o tipo de erro “Juntou”.
- **O formato “errado → certo” com explicação** (Joaquim e Gabriel Borges) é o mesmo do diagnóstico do SkySpell. A diferença é que o app mostra o erro **da própria pessoa**, e não um erro genérico.
- **Os criadores ensinam para todos ao mesmo tempo.** O SkySpell pode ser o lugar onde a pessoa pratica, no seu ritmo, o que esses criadores explicam.

**Limites:** a análise usou só as legendas dos vídeos, sem assistir a eles. Outros criadores grandes encontrados (Marco Castello, Everton Swirk, Teacher Silvio Paulo) ainda não foram conferidos.

## Pragmática: o inglês do dia a dia, do jeito que se fala lá fora

Além de ouvir e escrever certo, a pessoa precisa saber dizer as coisas de um jeito que soe educado e natural. Essa área se chama pragmática, e ensiná-la tem efeito comprovado em várias metanálises.

- **O mesmo pedido soa diferente em cada cultura.** O projeto CCSARP comparou como pessoas de várias línguas fazem pedidos e pedem desculpas. Um dos achados: o nível de franqueza adequado a cada situação muda de uma cultura para outra ([Blum-Kulka e Olshtain, 1984, Applied Linguistics](https://benjamins.com/online/ebop/publications/1512); [resumo da Universidade de Minnesota](https://archive.carla.umn.edu/speechacts/requests/strategies.html)). É o caso do “I want”, que soa direto demais em inglês.
- **Ensinar pragmática funciona e o efeito dura.** Uma metanálise de 39 estudos encontrou efeitos maiores no ensino por computador do que no presencial, e efeitos mantidos ao longo do tempo ([Yousefi e Nassaji, 2019](https://www.jbe-platform.com/content/journals/10.1075/itl.19012.you)). Outra, com 50 estudos, mostrou efeitos significativos e duradouros ([Plonsky e Zhuang, 2019, citado em Ren, Li e Lü, 2022](https://www.bohrium.com/paper-details/a-meta-analysis-of-the-effectiveness-of-second-language-pragmatics-instruction/864951629646921932-9980)).
- **O público procura esse tema.** Dois shorts da Teacher Elza sobre quando usar “I want” têm cerca de 2,9 milhões de visualizações cada (varredura de 17/12/2026).

**Técnicas para o app:**

1. **Pragmática como conteúdo do ditado, não como tipo de erro:** as frases ditadas são frases reais do dia a dia, já na forma educada (“Could I have…”, “I’d like…”, “Would you mind…”).
2. **Uma linha de porquê depois do ditado:** “Lá fora, *I want* pode soar grosseiro. *I’d like* é o jeito educado de pedir.”
3. **Situações do dia a dia** (restaurante, aeroporto, trabalho) organizam as frases e se ligam ao motivo que a pessoa informou no primeiro uso.

Ressalva: a maior parte desses estudos mede a compreensão e a produção de pedidos em sala de aula. Usar pragmática dentro de ditado é uma combinação nova, a testar no MVP.

## Técnicas por pilar do diferencial

Cada pilar do Ato II tem pelo menos uma técnica com base em pesquisa e uma pergunta que o MVP pode responder.

| Pilar | Técnica | Base | O que testar no MVP |
| --- | --- | --- | --- |
| Método (do som à frase, com ditado) | Ditado com várias vozes e feedback palavra por palavra | HVPT (Uchihara et al.); Field (2008) | A pessoa entende mais áudios novos depois de 4 semanas? |
| O erro de quem pensa em português | Banco de erros por par de sons e por regra de escrita; exercício para cada causa | Flege e Bohn (2021); Hayes-Harb e Barrios (2021); estudos da UFSC | Os três tipos de erro cobrem quase todos os erros? Quantos caem em “Outro”? |
| O porquê do Termômetro | Cruzar o que a pessoa sentiu com o acerto real e ajustar a próxima tarefa | Bjork, Dunlosky e Kornell (2013) | Quem diz “fácil” e erra melhora quando o ponto volta logo? |
| Evolução real | Revisão espaçada em D+1, D+3, D+7, com o ditado como tentativa de lembrar | Roediger e Karpicke (2006); Cepeda et al. (2006) | Quantos erros a pessoa escreve certo em D+7 e D+30? |
| App “vivo” | Modelo de domínio por par de sons × tipo de erro; IA explica e gera o próximo ditado | Corbett e Anderson (1995); VanLehn (2011); Escalante et al. (2023) | A explicação da IA está certa? Quanto custa por aluno? |
| Constância sem ofensivas | Momento fixo do dia, prova de evolução, nenhuma punição por falta | Lally et al. (2010); Ryan e Deci (2000) | A pessoa volta na semana 2, 3 e 4 sem ofensiva? |

## Limites e cuidados de comunicação

As referências permitem dizer que o SkySpell é **baseado em pesquisa**, mas não que seu resultado está **comprovado**.

- Usar “inspirado em” e “baseado em pesquisa sobre”. Evitar “validado”, “comprovado” e “científico” sozinhos até o MVP gerar dados.
- Não citar Montessori no pitch nem na documentação como base do método.
- Divulgadores (Wyner, Kaufmann, Olly Richards) ficam fora da base científica.
- Revisão espaçada e dificuldade adaptativa sozinhas não são diferencial: o Duolingo já faz as duas.

**Nome do método: sugestão para o grupo decidir**

“Alfabetização” é fácil de entender, mas tem dois problemas. Na pesquisa, o termo se refere a crianças aprendendo a ler a língua materna, e o decreto da Política Nacional de Alfabetização tem como público-alvo a primeira infância ([Decreto 9.765/2019](https://planalto.gov.br/ccivil_03/_Ato2019-2022/2019/Decreto/D9765.htm)). Isso repete a objeção feita a Montessori. A técnica por trás da alfabetização, porém, não é só para crianças: os estudos abaixo foram feitos com adultos aprendendo inglês.

O termo que a pesquisa usa para o que o SkySpell faz com adultos é **instrução fônica em segunda língua** (em inglês, *L2 phonics*): o ensino explícito das relações entre letras e sons da nova língua.

- Universitários chineses que tiveram 12 semanas de instrução fônica em inglês melhoraram a decodificação ([Li e Woore, Universidade de Oxford](https://ora.ox.ac.uk/objects/uuid:de38c21b-7524-49ab-91d2-80af0571dcd4)).
- Uma intervenção fônica adaptada funcionou para a escrita (ortografia) de adultos aprendendo inglês ([Martin, 2024, Education Sciences](https://doaj.org/article/e8c44103641c49e9b2755ae722201cff)).
- Na escuta, o nome é **processamento ascendente** (*bottom-up*): do fonema à palavra e à frase. Um estudo usou ditado para medir o efeito de atividades desse tipo ([Siegel e Siegel](https://pressto.amu.edu.pl/index.php/ssllt/article/download/4322/4386/8384)).

Cuidado: no Brasil, “método fônico” e “instrução fônica” estão no centro de um debate sobre alfabetização infantil e letramento ([análise na SciELO](https://scielo.br/j/er/a/hGhKNT9STgrFtttrNmBHvVm/?lang=en)). No pitch, o termo técnico pode gerar ruído.

Proposta para o grupo avaliar:

| Onde | Termo sugerido |
| --- | --- |
| Documentação técnica e referências do MBA | Instrução fônica em segunda língua + processamento ascendente com ditado |
| Pitch e comunicação com o público | “Do som à escrita” ou “aprender inglês do jeito que aprendemos a ler e escrever” (analogia, não método) |

**Vocabulário: termo acadêmico × nome de produto**

O nome oficial de cada parte do método é o termo acadêmico. Os nomes de produto podem ser usados no app e no pitch, desde que apontem para um conceito científico. Nome de produto sem termo acadêmico fica marcado como “a validar”.

| Parte do método | Termo acadêmico (oficial) | Fonte | Nome de produto | Situação |
| --- | --- | --- | --- | --- |
| Do som à escrita, com ditado | Instrução fônica em segunda língua + processamento ascendente | Li e Woore; Siegel e Siegel | “Do som à escrita” | Entra |
| Classificar o erro | Análise de erros: assimilação ao som do português, transferência da escrita, segmentação lexical, transferência da língua materna | Flege e Bohn; Bassetti et al.; Field; Selinker | Diagnóstico (ou Radar) | Entra; o grupo escolhe o nome |
| Como foi, e por quê | Autoavaliação metacognitiva (julgamentos de aprendizagem) | Bjork, Dunlosky e Kornell (2013) | Termômetro | Entra |
| Palavras erradas que voltam | Prática de recuperação espaçada | Roediger e Karpicke; Cepeda et al. | Caderno de Erros | Entra |
| App que se ajusta à pessoa | Ensino adaptativo com modelagem do aluno (*knowledge tracing*) | Corbett e Anderson; VanLehn | App “vivo” | Entra |
| Mostrar o que o app sabe da pessoa | Modelo do aluno aberto | Bull e Kay | Tela “o que o SkySpell sabe de você” | Entra |
| A pessoa escolhe quanta explicação quer | Oferecer escolha | Deci et al. (1994) | Seletor de fricção | Entra |
| Frases do dia a dia, do jeito educado | Pragmática | Blum-Kulka e Olshtain; Plonsky e Zhuang | (sem nome) | Entra |
| Voltar aos mesmos sons com mais complexidade | Currículo em espiral + revisão espaçada | [Harden e Stamper, 1999](https://faculty.med.virginia.edu/facultyaffairs/files/2016/04/2010-3-23.pdf) (conceito de Bruner, 1960); Cepeda et al. | Espiral de 4 camadas | Entra. A espiral é princípio de desenho de curso; a prova de eficácia vem da revisão espaçada. As “4 camadas” são criação própria |
| Usar um som do português para chegar ao som do inglês | Língua materna como ponto de referência | [L1 point of reference](https://js.vnu.edu.vn/FS/article/view/4666/4209); [aproximação por sons da língua materna](https://preview.aclanthology.org/ingest-ijcnlp-aacl/2025.ijcnlp-short.35.pdf); PAM-L2 ([Best e Tyler, 2007](https://pmc.ncbi.nlm.nih.gov/articles/PMC3631263)) | Ponte Fonética | Entra com cuidado: sempre mostrar a diferença em relação ao português, nunca trocar um som pelo outro. A semelhança entre as línguas nem sempre ajuda ([Chang, 2018](https://open.bu.edu/bitstream/handle/2144/31331/Chang_Routledge_accepted.pdf?sequence=1)) |
| Caminho claro, um passo de cada vez | Aprendizagem para o domínio + metas próximas com feedback + caminho visível | [Kulik, Kulik e Bangert-Drowns, 1990](https://www.academia.edu/81783373/Effectiveness_of_Mastery_Learning_Programs_A_Meta_Analysis); [Locke e Latham, 2002](<https://goal-lab.psych.umn.edu/orgpsych/2020/readings/5.%20Motivation/Locke%20&%20Latham%20(2002).pdf>); [Molenaar et al., 2020](https://learninganalytics.upenn.edu/ryanbaker/learningpath.pdf) | GPS | Entra como nome de produto, sem travar a pessoa numa etapa: a metanálise indica que esses programas podem reduzir a conclusão do curso |
| Comparação do começo com hoje | Medida de retenção (início × fim) | (sem fonte conferida) | Dia 1 × Dia 30 ou Dossiê | A validar |

## Referências

Links abertos ou conferidos em 17/12/2026. Os marcados com (\*) foram conferidos só pela página de busca ou de resumo, e vale abrir antes de citar no MBA.

**Aquisição de segunda língua**

- Krashen, S. (1982). [Principles and Practice in Second Language Acquisition](https://www.sdkrashen.com/content/books/principles_and_practice.pdf) (\*)
- Nation, P. (2007). [The four strands](https://www.tandfonline.com/doi/abs/10.2167/illt039.0). Innovation in Language Learning and Teaching (\*)
- Selinker, L. (1972). [Interlanguage](https://www.degruyterbrill.com/document/doi/10.1515/iral.1972.10.1-4.209/html). IRAL (\*)
- Schmidt, R. (1990). [The Role of Consciousness in Second Language Learning](https://academic.oup.com/applij/article-abstract/11/2/129/163482). Applied Linguistics
- Lyster, R. e Saito, K. (2010). [Oral feedback in classroom SLA: a meta-analysis](https://escholarship.mcgill.ca/downloads/6w924g64b). SSLA

**Pragmática**

- Blum-Kulka, S. e Olshtain, E. (1984). [Requests and apologies: a cross-cultural study of speech act realization patterns (CCSARP)](https://benjamins.com/online/ebop/publications/1512). Applied Linguistics
- Yousefi, M. e Nassaji, H. (2019). [A meta-analysis of the effects of instruction and corrective feedback on L2 pragmatics](https://www.jbe-platform.com/content/journals/10.1075/itl.19012.you). ITL
- Ren, W., Li, S. e Lü, X. (2022). [A meta-analysis of the effectiveness of second language pragmatics instruction](https://www.bohrium.com/paper-details/a-meta-analysis-of-the-effectiveness-of-second-language-pragmatics-instruction/864951629646921932-9980). Applied Linguistics (\*)

**Fala, escuta e escrita**

- Flege, J. e Bohn, O.-S. (2021). [The Revised Speech Learning Model (SLM-r)](https://www.cambridge.org/core/books/abs/second-language-speech-learning/revised-speech-learning-model-slmr/7A720FCB65B653B00C766A436908B1A7). Cambridge University Press
- Field, J. (2008). [Listening in the Language Classroom](https://www.cambridge.org/core/books/listening-in-the-language-classroom/2119E4D62387E5A3B43B0A95E0BBAABE). Cambridge University Press
- Uchihara, T., Karas, M. e Thomson, R. [HVPT: a meta-analysis of L2 perceptual training studies](https://www.cambridge.org/core/product/6ABB8C1F32D88D53EA8D05A4565E76F6/core-reader). SSLA
- Uchihara, T., Karas, M. e Thomson, R. (2024). [Does perceptual HVPT improve L2 speech production?](https://www.cambridge.org/core/product/E38D8F5CE65DC708137B0E95F97C6BC7) Applied Psycholinguistics
- Hayes-Harb, R. e Barrios, S. (2021). [The influence of orthography in second language phonological acquisition](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/216E90B9C2E165FF042E1D4AC80D7D3C/S0261444820000658a.pdf/influence_of_orthography_in_second_language_phonological_acquisition.pdf). Language Teaching
- Bassetti, B., Escudero, P. e Hayes-Harb, R. (2015). [Second language phonology at the interface between acoustic and orthographic input](https://wrap.warwick.ac.uk/70893). Applied Psycholinguistics
- Oller, J. (1971). Dictation as a device for testing foreign-language proficiency. English Language Teaching, 25(3) ([citado aqui](https://cvc.cervantes.es/Ensenanza/Biblioteca_Ele/asele/pdf/01/01_0033.pdf))
- Li, S. e Woore, R. [The effects of phonics instruction on L2 phonological decoding and vocabulary learning](https://ora.ox.ac.uk/objects/uuid:de38c21b-7524-49ab-91d2-80af0571dcd4). Universidade de Oxford
- Martin, K. (2024). [How a phonics-based intervention, L1 orthography, and item characteristics impact adult ESL spelling knowledge](https://doaj.org/article/e8c44103641c49e9b2755ae722201cff). Education Sciences
- Siegel, J. e Siegel, A. [Getting to the bottom of L2 listening instruction](https://pressto.amu.edu.pl/index.php/ssllt/article/download/4322/4386/8384). SSLLT

**Brasileiros aprendendo inglês**

- Zimmer, M., Silveira, R. e Alves, U. (2009). [Pronunciation Instruction for Brazilians: Bringing Theory and Practice Together](https://cspcontents.s3.eu-west-1.amazonaws.com/master/samples/978-1-4438-0346-5-sample.pdf). Cambridge Scholars
- Rauber, A., Escudero, P., Bion, R. e Baptista, B. (2005). [The interrelation between the perception and production of English vowels by native speakers of Brazilian Portuguese](https://www.isca-archive.org/interspeech_2005/rauber05_interspeech.pdf). Interspeech
- Nobre-Oliveira, D. (2007). [The effect of perceptual training on the learning of English vowels by Brazilian Portuguese speakers](https://repositorio.ufsc.br/handle/123456789/90286). Tese, UFSC
- [Produção de vogais do inglês por graduandos brasileiros](https://scielo.br/j/ides/a/hnQ5msLsspGbn9YJtb5zy7f/?lang=en). Ilha do Desterro
- Rosa, E. e Silveira, R. [The effect of perception training with natural and synthetic stimuli](https://periodicos.ufsc.br/index.php/desterro/article/download/98089/57889/402313). Ilha do Desterro

**Memória e metacognição**

- Bjork, R., Dunlosky, J. e Kornell, N. (2013). [Self-regulated learning: beliefs, techniques, and illusions](https://pubmed.ncbi.nlm.nih.gov/23020639/). Annual Review of Psychology
- Roediger, H. e Karpicke, J. (2006). [Test-enhanced learning](https://pubmed.ncbi.nlm.nih.gov/16507066/). Psychological Science (\*)
- Cepeda, N. et al. (2006). [Distributed practice in verbal recall tasks](https://pubmed.ncbi.nlm.nih.gov/16719566/). Psychological Bulletin
- Settles, B. e Meeder, B. (2016). [A trainable spaced repetition model for language learning](https://aclanthology.org/P16-1174/). ACL
- Ye, J., Su, J. e Cao, Y. (2022). [A stochastic shortest path algorithm for optimizing spaced repetition scheduling](https://scholar.hit.edu.cn/en/publications/a-stochastic-shortest-path-algorithm-for-optimizing-spaced-repeti/). KDD

**Feedback, sistemas adaptativos e IA**

- Shute, V. (2008). [Focus on formative feedback](https://myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf). Review of Educational Research
- Corbett, A. e Anderson, J. (1995). [Knowledge tracing](https://link.springer.com/doi/10.1007/BF01099821). User Modeling and User-Adapted Interaction
- VanLehn, K. (2011). [The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems](https://eric.ed.gov/?id=EJ946764). Educational Psychologist
- Kulik, J. e Fletcher, J. D. (2016). [Effectiveness of intelligent tutoring systems](https://apps.dtic.mil/sti/pdfs/AD1030353.pdf). Review of Educational Research
- Escalante, J., Pack, A. e Barrett, A. (2023). [AI-generated feedback on writing](https://link.springer.com/article/10.1186/s41239-023-00425-2). International Journal of Educational Technology in Higher Education
- Luo, N. et al. (2026). [Impact of prompt sophistication on ChatGPT’s output for automated written corrective feedback](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S095834402510044X). ReCALL

**Motivação e hábito**

- Ryan, R. e Deci, E. (2000). [Self-determination theory and the facilitation of intrinsic motivation](https://pubmed.ncbi.nlm.nih.gov/11392867/). American Psychologist
- Lally, P. et al. (2010). [How are habits formed](https://repositorio.ispa.pt/entities/publication/fae72a1c-b2b6-4991-9951-5d20b607f688). European Journal of Social Psychology

**Vocabulário do método**

- Harden, R. e Stamper, N. (1999). [What is a spiral curriculum?](https://faculty.med.virginia.edu/facultyaffairs/files/2016/04/2010-3-23.pdf) Medical Teacher
- [The L1 point of reference approach to English pronunciation teaching](https://js.vnu.edu.vn/FS/article/view/4666/4209). VNU Journal of Foreign Studies (2021)
- [Compositional phoneme approximation for L2 pronunciation training](https://preview.aclanthology.org/ingest-ijcnlp-aacl/2025.ijcnlp-short.35.pdf). IJCNLP (2025)
- Best, C. e Tyler, M. (2007). PAM-L2, resumido em [estudo no PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3631263) e em [Tyler, Aarhus University Press](https://ebooks.au.dk/aul/catalog/download/322/218/990)
- Chang, C. (2018). [The phonetics of second language learning and bilingualism](https://open.bu.edu/bitstream/handle/2144/31331/Chang_Routledge_accepted.pdf?sequence=1). Routledge
- Kulik, C., Kulik, J. e Bangert-Drowns, R. (1990). [Effectiveness of mastery learning programs: a meta-analysis](https://www.academia.edu/81783373/Effectiveness_of_Mastery_Learning_Programs_A_Meta_Analysis). Review of Educational Research
- Locke, E. e Latham, G. (2002). [Building a practically useful theory of goal setting and task motivation](<https://goal-lab.psych.umn.edu/orgpsych/2020/readings/5.%20Motivation/Locke%20&%20Latham%20(2002).pdf>). American Psychologist
- Molenaar, I. et al. (2020). [Personalized visualizations to promote young learners’ SRL: the Learning Path App](https://learninganalytics.upenn.edu/ryanbaker/learningpath.pdf). LAK

**Limites de Montessori**

- Lillard, A. et al. (2021). [An association between Montessori education in childhood and adult wellbeing](https://pubmed.ncbi.nlm.nih.gov/34899465/). Frontiers in Psychology
- Brandão, D. e Martín, J. (2012). [Método de Montessori aplicado à demência](https://www.scielo.br/j/rgenf/a/5Cw57rh7cSt8fxqnKdNMGNg/?lang=pt). Revista Gaúcha de Enfermagem
