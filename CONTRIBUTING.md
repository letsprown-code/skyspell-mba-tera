# Como trabalhamos

[← Início](README.md)

## Onde fica cada coisa

A pasta diz em que etapa a coisa está:

| Pasta | Etapa | O que entra |
|---|---|---|
| `discovery/` | Em discussão | Hipóteses, entrevistas (sem dados pessoais), rascunhos e pendências |
| `docs/` | Decidido | Os três atos, a arquitetura, as decisões e o glossário |
| `design/` | Aprovado | Links do Figma e protótipos aprovados |

Uma coisa só sai de `discovery/` para `docs/` depois que o grupo decide, e a decisão entra no [registro de decisões](docs/decisoes/README.md).

## Regras de Git

**Nada vai direto para a `main`.** Toda mudança, inclusive de texto, entra por branch e pull request (PR).

- **Nome da branch:** `<tipo>/<assunto-em-kebab-case>`, sem acento. Ex.: `docs/sintese-entrevista-e03`.
- **Mensagem do commit:** `<tipo>: <descrição>`. Ex.: `docs: síntese da entrevista E03`.
- **Tipos:** `docs` (documentação), `feat` (funcionalidade), `fix` (correção), `refactor`, `test`, `chore` (manutenção).
- **Um commit por tarefa.**
- **Revisão:** pelo menos uma pessoa do grupo aprova o PR antes do merge.

O PR usa o modelo em [`.github/pull_request_template.md`](.github/pull_request_template.md): **Por quê**, **O que muda** e **Como conferir**.

## Diagramas

- Arquitetura no [modelo C4](https://c4model.com/), em SVG gerado por [`tools/diagramas.py`](tools/diagramas.py) ([ADR-0004](docs/decisoes/ADR-0004-diagramas-c4-em-svg.md)). Para mudar um diagrama, edite o script e rode `python3 tools/diagramas.py`.
- Siga a legenda e as cores de [docs/arquitetura](docs/arquitetura/README.md#como-ler-os-diagramas).
- Ilustrações que explicam o produto (capa, caminho, fluxos para quem lê) ficam em [`docs/assets/`](docs/assets/), em SVG, com texto alternativo na imagem (`![descrição](arquivo.svg)`). Use a paleta da [identidade visual](design/identidade-visual.md): preto `#0D0D0D` só para texto, cinzas para caixas e linhas, e verde-limão `#DFFF00` só como destaque.
- Antes de abrir o PR, confira se o diagrama aparece na aba "Preview" do GitHub.

## O que nunca entra aqui

Este repositório é **público**.

- Dados pessoais: nomes de pessoas entrevistadas, telefones, e-mails, áudios, fotos, respostas da planilha do MVP.
- Senhas, chaves de API, tokens ou qualquer credencial.
- Valores, contratos ou qualquer informação comercial sigilosa.
- Material de escolas, livros ou cursos de idiomas: o conteúdo do SkySpell é autoral.

Se algo assim entrar por engano, avise o grupo **antes** de fazer o merge.
