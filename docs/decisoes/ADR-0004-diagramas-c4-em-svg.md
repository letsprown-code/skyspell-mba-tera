# ADR-0004 · Diagramas C4 em SVG, gerados por script

[← Decisões](README.md)

- **Situação:** Aceito. As cores do item 1 foram trocadas pelas do app no [ADR-0005](ADR-0005-cores-da-identidade-do-app.md).
- **Data:** 11/12/2026
- **Substitui:** os itens 3 e 4 do [ADR-0003](ADR-0003-c4-em-mermaid.md) (diagramas em Mermaid). O resto do ADR-0003 continua valendo.

## Contexto

A primeira versão dos diagramas C4 foi escrita em Mermaid. O layout automático do Mermaid deixou os diagramas difíceis de ler: setas cruzando, rótulos encavalados e nenhum controle sobre onde cada caixa fica. O grupo precisa de diagramas que qualquer pessoa entenda de primeira, inclusive no Demoday.

## Decisão

1. Os diagramas C4 e o fluxo dinâmico são **SVG**, desenhados com as cores, as etiquetas ([Pessoa], [Sistema], [Container], [Sistema externo]) e a fronteira tracejada do [modelo C4](https://c4model.com/).
2. O **fluxo dinâmico** usa **raias**: uma coluna por participante, etapas numeradas e losangos de decisão.
3. Os SVG são **gerados por um script** ([`tools/diagramas.py`](../../tools/diagramas.py)), para que o desenho seja texto revisável no PR, como no Mermaid.
4. Cada diagrama na página tem **texto alternativo** e uma tabela que repete o essencial em palavras.

## Consequências

- ✅ Layout controlado: cada caixa e cada seta ficam onde ajudam a leitura.
- ✅ O GitHub mostra o SVG direto na página, sem ferramenta extra.
- ⚠️ Editar exige rodar o script (Python 3). As instruções estão na [página de arquitetura](../arquitetura/README.md#como-editar-os-diagramas).
- ⚠️ Posições são escritas à mão: ao acrescentar uma caixa, é preciso conferir o desenho antes do PR.
