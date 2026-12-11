# ADR-0002 · PWA antes das lojas

[← Decisões](README.md)

- **Situação:** Aceito
- **Data:** 11/12/2026

## Contexto

Depois do MVP Mágico de Oz, se a decisão da semana 5 for seguir, o SkySpell vira software. A fundadora quer o SkySpell disponível para as pessoas antes de passar pelo processo das lojas de apps (App Store e Google Play).

## Decisão

A primeira versão do app é um **PWA** (Progressive Web App): funciona no navegador e pode ser instalado na tela do celular, sem passar pelas lojas. A publicação nas lojas fica para depois.

Esta decisão **não muda a ordem**: Discovery e MVP Mágico de Oz continuam antes do app ([ADR-0001](ADR-0001-mvp-magico-de-oz-antes-do-app.md)).

## Consequências

- ✅ Um código só, feito com tecnologia web, roda no celular e no computador (MDN).
- ✅ A pessoa pode instalar o app direto do navegador, sem passar por uma loja (MDN).
- ⚠️ **No iPhone, a notificação só funciona com o app adicionado à Tela de Início.** Os lembretes de revisão (D+7 e D+30) dependem disso, então o onboarding precisa ensinar esse passo.

## Fontes

- [MDN, Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)
- [WebKit, Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/)
