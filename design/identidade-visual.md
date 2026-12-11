# Identidade visual

[← Design](README.md)

As cores, a fonte e a marca do SkySpell vêm do **Let's Code Design System v1.0**, o mesmo usado no protótipo navegável do app. Os diagramas de [arquitetura](../docs/arquitetura/README.md) e as ilustrações do repositório usam esta paleta, para o projeto ter uma cara só. A decisão está no [ADR-0005](../docs/decisoes/ADR-0005-cores-da-identidade-do-app.md).

## Cores

| Cor | Código | Onde usar |
|---|---|---|
| Preto | `#0D0D0D` | Só texto: títulos e corpo. Não usar como fundo de caixa, porque deixa a página pesada |
| Cinza-escuro | `#5E5E5E` | Caixas de pessoa nos diagramas, etapa em andamento, texto secundário |
| Cinza-médio | `#8A8A8A` | Setas, contornos e linhas |
| Cinza-claro | `#C7C7C7` · `#E5E5E5` | Bordas suaves, divisórias, itens desativados |
| Cinza de fundo | `#F5F5F5` | Fundos de cartão, raias e sistemas externos |
| Branco | `#FFFFFF` | Fundo principal e containers |
| Verde-limão | `#DFFF00` | **Só destaque**: o sistema em foco, o "você está aqui", a marca. No máximo cerca de 5% da tela |
| Verde-limão escuro | `#A0B300` | Contorno das peças em verde-limão e linhas finas de destaque |
| Verde-limão claro | `#F7FFBF` | Fundo de hipóteses e decisões, quando o destaque cheio seria demais |

## Regras de uso

- **Verde-limão nunca é cor de texto sobre fundo claro.** Sobre branco, o contraste é de 1,1:1 e ninguém lê. Ele entra como fundo, com texto preto por cima (17,1:1).
- **Texto branco só sobre o cinza-escuro `#5E5E5E`** (6,5:1), bem acima do contraste mínimo de 4,5:1 que a WCAG pede para texto normal.
- **Cinza no lugar do preto** nas caixas e linhas. O preto fica para o texto.
- Cada diagrama C4 traz a **legenda** das cores dentro dele. No fluxo dinâmico, o nome de cada raia faz esse papel.

## Fonte

**Inter**, em todos os pesos. Se a Inter não estiver instalada, as imagens caem para a fonte padrão do sistema.

## Marca

- **Nome:** `skyspell_`, em minúsculas, com o sublinhado em verde-limão.
- **A Sky:** a mascote, uma nuvem-robô (versão E do protótipo). Tem corpo de nuvem branca com contorno preto, visor preto, olhos verde-limão, antena com uma faísca e letras caindo como chuva, porque o som vira letra. Desenho: [`sky.svg`](../docs/assets/sky.svg). Aparece na [capa](../docs/assets/capa.svg).

  ![A Sky](../docs/assets/sky.svg)

## Para mudar uma cor

1. Mude a tabela acima.
2. Mude o bloco de cores no início de [`tools/diagramas.py`](../tools/diagramas.py) e rode `python3 tools/diagramas.py`.
3. Mude as ilustrações em [`docs/assets/`](../docs/assets/).
4. Registre a mudança em [decisões](../docs/decisoes/README.md).
