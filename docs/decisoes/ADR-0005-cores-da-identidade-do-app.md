# ADR-0005 · Diagramas e ilustrações com as cores do app

[← Decisões](README.md)

- **Situação:** Aceito
- **Data:** 11/12/2026
- **Atualiza:** as cores do item 1 do [ADR-0004](ADR-0004-diagramas-c4-em-svg.md). O resto do ADR-0004 continua valendo.

## Contexto

Os primeiros diagramas C4 usavam os azuis que aparecem nos exemplos do modelo C4, e as ilustrações seguiram a mesma paleta. O protótipo navegável do app, porém, já usa outra identidade: o Let's Code Design System, em preto, branco, cinzas e verde-limão. O repositório ficava com uma cara e o app com outra.

O próprio modelo C4 não exige cores. A notação é livre, desde que seja coerente entre os diagramas e que cada diagrama tenha uma legenda ([c4model.com, notação](https://c4model.com/diagrams/notation)).

## Decisão

1. Diagramas C4, fluxo dinâmico e ilustrações usam a paleta da [identidade visual](../../design/identidade-visual.md).
2. **Cinza no lugar do preto** nas caixas e linhas. O preto `#0D0D0D` fica só para o texto.
3. **Verde-limão `#DFFF00` só como destaque:** o sistema em foco e o "você está aqui".
4. **Legenda dentro de cada diagrama C4**, não só na página. No fluxo dinâmico, o nome de cada raia cumpre esse papel.
5. **Texto centralizado** na altura de cada caixa.
6. As cores ficam num bloco só, no início de [`tools/diagramas.py`](../../tools/diagramas.py). Trocar a paleta é mudar esse bloco e rodar o script.

## Consequências

- O repositório, o protótipo e o material do Demoday ficam com a mesma identidade.
- Quem abrir um diagrama solto, fora da página, ainda entende as cores pela legenda.
- O contraste é conferido: texto branco só sobre `#5E5E5E` (6,5:1) e texto preto sobre verde-limão (17,1:1).
- Mudar a identidade no futuro pede mudar a tabela de cores, o bloco do script e as ilustrações em `docs/assets/`.
