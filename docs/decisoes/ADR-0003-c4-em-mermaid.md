# ADR-0003 · Arquitetura em C4, escrita em Mermaid

[← Decisões](README.md)

- **Situação:** Aceito, com os itens 3 e 4 substituídos pelo [ADR-0004](ADR-0004-diagramas-c4-em-svg.md) (diagramas em SVG)
- **Data:** 11/12/2026

## Contexto

O grupo tem perfis diferentes (produto, design, dados, tecnologia e negócio). A arquitetura precisa ser entendida por todos, ficar junto da documentação e mudar no mesmo PR que muda o produto.

## Decisão

1. Usar o **modelo C4** ([c4model.com](https://c4model.com/)), que mostra a arquitetura em níveis de zoom: contexto, containers e componentes.
2. Fazer agora os **níveis 1 e 2** do MVP Mágico de Oz e o **nível 1 do app como hipótese**. O nível 2 do app vem depois da decisão da semana 5; o nível 3, depois do MVP.
3. Escrever os diagramas em **Mermaid**, dentro dos arquivos `.md`, porque o GitHub mostra o desenho direto na página ([documentação do GitHub](https://docs.github.com/pt/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)).
4. Usar `flowchart` com as cores e a legenda do C4, em vez do tipo `C4Context` do Mermaid, que ainda é experimental ([documentação do Mermaid](https://mermaid.js.org/syntax/c4.html)).
5. Para **explicar o produto** a quem lê (capa, caminho do projeto, uma sessão), usar ilustrações em SVG feitas à mão, em `docs/assets/`, com texto alternativo. Os diagramas técnicos continuam em Mermaid.

## Consequências

- ✅ O diagrama é texto: dá para revisar no PR, linha a linha.
- ✅ Não depende de ferramenta paga nem de licença.
- ⚠️ O layout é automático; diagramas grandes precisam ser quebrados em partes.
- ⚠️ Quando o `C4Context` do Mermaid ficar estável, podemos migrar (novo ADR).
