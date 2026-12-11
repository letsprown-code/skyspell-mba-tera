# Ato II · Solução e diferenciais

[← Documentação](README.md) · Segundo ato do One Pager da Tera: o que propomos, por que é diferente e quão difícil é copiar.

## Em uma frase

O SkySpell é um app de idiomas **"vivo"**: ele se ajusta à próxima etapa de cada pessoa, de acordo com a realidade dela, e usa o feedback de quem estuda para melhorar a próxima tarefa, o conteúdo e a própria ferramenta.

> Não descrever o SkySpell como "app de inglês pelo som". O som é parte do método, não a motivação.

## O método

Inspirado na alfabetização: do pequeno ao grande (sons e letras, palavras, frases), escrevendo o tempo todo, com **ditado**. Na comunicação, dizer "inspirado em", não "replica".

Premissas:

1. **Facilitador:** o app complementa quem estuda uma língua; pode andar junto com um curso.
2. **"Vivo":** a próxima tarefa depende da evolução e do que a pessoa diz sentir, não de uma sequência fixa.
3. **Explicar o erro:** o ditado mostra por que a pessoa errou, não só se acertou.
4. **Ciclo de feedback:** o retorno de quem estuda ajusta a tarefa, o conteúdo e o produto.
5. **Resultado real:** o avanço é medido por evidência (Dia 1 comparado com hoje).
6. **Conteúdo autoral:** nenhum material de escola ou livro entra no produto.

## Os quatro pilares do diferencial

| Pilar | O que é | Por que os outros não têm |
|---|---|---|
| **Método de alfabetização** | Do pequeno ao grande, escrevendo sempre, com ditado | Não encontramos um app grande com esse método para adultos ("não encontrado" não prova que não existe) |
| **O erro de quem pensa em português** | O ditado classifica a causa do erro, e cada causa leva a um exercício diferente | As explicações dos concorrentes são genéricas. Os dados de erros de brasileiros viram um ativo que um app global não tem |
| **O porquê do Termômetro** | Fácil, moderado ou difícil, **e por quê**, cruzado com o tipo de erro e com o acerto real | O Anki pergunta se foi difícil; ninguém pergunta o motivo e cruza com o diagnóstico |
| **Evolução real** | Dia 1 ao lado de hoje; escrever certo em D+7 e D+30 o que errou | A categoria mede ofensiva, pontos e ranking |

**Posicionamento proposto:** "Os outros apps corrigem o seu inglês. O SkySpell entende o erro de quem pensa em português."

## Como o diagnóstico funciona

| Tipo de erro | Exemplo | O que acontece na próxima sessão |
|---|---|---|
| **Ouvido** (não ouviu o som) | wan → want | Treina o som que faltou |
| **Português** (ouviu certo, escreveu com a regra do português) | kofi → coffee | Mostra que a pessoa ouviu certo e ensina a regra de escrita |
| **Juntou** (não separou as palavras) | alota → a lot of | Mostra onde cada palavra começa e termina |
| **Outro** | Qualquer erro fora dos 3 | Fica anotado, para ver se falta um tipo (suposição S2) |

## Como o Termômetro muda a próxima tarefa

| A pessoa disse | Resultado | Próxima sessão |
|---|---|---|
| Fácil | Acertou | Avança; o ponto volta só na revisão |
| Fácil | Errou | Mostra o erro com cuidado; o ponto volta logo |
| Difícil | Acertou | Elogia e mostra a prova de que ela sabe |
| Difícil | Errou | Explica de outro jeito, em passos menores, e volta um degrau |

## Da oportunidade à solução

Árvore de oportunidades: de cima para baixo responde "como?"; de baixo para cima, "por quê?".

```mermaid
flowchart TD
  I["🎯 Impacto: o adulto brasileiro entende o que ouve<br/>e escreve certo em inglês"]
  I --> O1["Oportunidade: não reconhece<br/>a palavra quando ouve"]
  I --> O2["Oportunidade: erra e<br/>não sabe por quê"]
  I --> O3["Oportunidade: aprende hoje<br/>e esquece na semana seguinte"]
  I --> O4["Oportunidade: larga o app porque<br/>é jogo, não aprendizado"]
  O1 --> H1["Solução: ditado com áudio normal e devagar"]
  O2 --> H2["Solução: diagnóstico dos 3 tipos de erro,<br/>explicado em português"]
  O2 --> H3["Solução: Termômetro muda<br/>a próxima explicação"]
  O3 --> H4["Solução: Caderno de Erros<br/>com revisão em D+1, D+3 e D+7"]
  O4 --> H5["Solução: mostrar evolução real<br/>(Dia 1 × Dia 30, na própria voz)"]
  H2 --> E1["🧪 MVP Mágico de Oz: KR1 e KR2"]
  H3 --> E1
  H4 --> E1
  H5 --> E2["🧪 Pergunta da semana 4"]
```

## Quão replicáveis são os diferenciais

Uma funcionalidade isolada, um app grande copia. O que protege o SkySpell é **o método somado aos dados de erros de brasileiros**, que só se acumulam com uso.

## Modelo de negócio

Ainda **não decidido**. Pela [ordem do trabalho](03-roadmap-e-crescimento.md#a-ordem-do-trabalho), preço e canais vêm depois da validação. O que já se sabe e o que falta responder:

| Pergunta | O que já temos | Onde se resolve |
|---|---|---|
| **Quem paga?** A pessoa que estuda, ou também escolas e empresas? | O público é o adulto brasileiro. Ser complemento de curso ou caminho completo ainda é dúvida (D2) | Entrevistas |
| **Quanto e como cobrar?** Existe versão grátis? | Dúvida D1. O KR4 testa se 3 de 8 pessoas aceitam pagar um valor simbólico **[validar]** | Fim da semana 4 do MVP |
| **Quanto custa atender cada aluno?** | Dúvida D4: modelo de linguagem e avaliação de pronúncia | Protótipo de software, depois do MVP |
| **Como cobrar sem repetir o que os usuários reclamam?** | Princípio já definido: avisar antes de renovar e cancelar em um toque ([Ato I](01-contexto-e-oportunidade.md#o-que-os-usuários-dos-concorrentes-reclamam)) | Já decidido |

> Valores e preços não entram neste repositório público enquanto o grupo não decidir publicá-los.

## Pontos em aberto

- **Tradução mental:** é um dos problemas, mas nada no escopo atual ataca isso diretamente. Definir o mecanismo ou não prometer. **[validar]**
- **Exemplos de erro do pitch** ainda precisam ser conferidos com o método. **[validar]**
- A lista completa está em [discovery/em-aberto.md](../discovery/em-aberto.md).
