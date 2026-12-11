# Protótipo navegável do SkySpell

[← Design](../README.md)

Onze telas em HTML que dá para clicar. São uma missão completa, do Dia 1 ao GPS do ciclo, e o login sem senha. Os botões mudam a tela, como no app, mas nada é gravado e não há áudio de verdade.

**Situação:** versão da fundadora, para o grupo avaliar. A evolução do protótipo pausa até a decisão da semana 5 do MVP ([ADR-0001](../../docs/decisoes/ADR-0001-mvp-magico-de-oz-antes-do-app.md)).

## As telas

| # | Tela | O que mostra |
|---|---|---|
| 1 | [Boas-vindas e Dia 1](Main.html) | Objetivo e tempo por dia. Sem vidas e sem sequência de dias |
| 2 | [Camada 1 · Ouvir](Escuta.html) | Áudio normal e devagar, a palavra ouvida e a ponte fonética |
| 3 | [Camada 2 · Ritmo](Ritmo.html) | Palavras fortes e fracas na frase |
| 4 | [Camada 3 · Ditado](Ditado.html) | Ouvir e escrever com o corretor desligado |
| 5 | [Camada 4 · Uso real](Uso.html) | A mesma frase no presente, no passado e no futuro |
| 6 | [Termômetro](Termometro.html) | Fácil, moderado ou difícil |
| 7 | [Radar e Caderno de Erros](Radar.html) | Como está o ouvido, som por som |
| 8 | [GPS do ciclo](GPS.html) | Onde a pessoa está e o que falta para o próximo nível |
| L1 | [Entrar sem senha](Entrar.html) | Passkey, código por e-mail, Google ou Apple |
| L2 | [Código por e-mail](Codigo.html) | Código de 6 números |
| L3 | [Conta pronta e passkey](ContaPronta.html) | Criar passkey para a próxima vez |

A página [`index.html`](index.html) mostra todas as telas lado a lado. Cada tela tem as setas ← → para ir para a anterior ou a próxima.

## Como abrir

O GitHub mostra o código dos arquivos `.html`, mas não abre a página. Há dois jeitos de ver:

1. **Pelo link do site do projeto (GitHub Pages):** `https://letsprown-code.github.io/skyspell-mba-tera/design/prototipo/`. Só funciona depois que o GitHub Pages estiver ligado no repositório.
2. **No seu computador:** baixe o repositório (*Code → Download ZIP*) e abra `design/prototipo/index.html` no navegador.

A [página interativa da arquitetura](../../docs/arquitetura/interativo.html) abre do mesmo jeito: `.../skyspell-mba-tera/docs/arquitetura/interativo.html`. Aberta direto do computador, ela mostra os diagramas como imagens, sem o destaque ao passar o mouse.

## Como é feito

- As telas usam a [identidade visual](../identidade-visual.md): Inter, preto só no texto, cinzas e verde-limão como destaque.
- Cada tela é um HTML com um `<template>` e uma classe `Component`, que guarda o estado da tela. `js/dclogic.js` e `js/telas.js` desenham a tela e ligam os botões. Não há dependências.
- Para mudar o texto de uma tela, edite o `<template>` do arquivo dela. Para mudar o comportamento, edite a classe `Component`.
- Nada de dados reais de pessoas: os textos são de exemplo.
