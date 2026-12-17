# Skille dla Claude od doner.cloud

Skille, których używamy przy budowie naszych serwisów i którymi się dzielimy. Każdy skill to jeden plik `SKILL.md`
w swoim katalogu. Po polsku.

| Skill | Do czego |
|---|---|
| [ui-design-frontend](ui-design-frontend/SKILL.md) | Projektowanie i budowa interfejsu: kierunek wizualny i makieta przed kodem, tokeny CSS, typografia, układ od 320 px, stany komponentów, WCAG 2.2 AA, CSP, hydratacja w frameworkach SSR, testy i lista kontrolna przed PR. |

## Instalacja

Claude Code, dla wszystkich projektów:

```sh
git clone https://github.com/adahyto/skills.git
mkdir -p ~/.claude/skills
cp -r skills/ui-design-frontend ~/.claude/skills/
```

Dla jednego projektu skopiuj katalog skilla do `.claude/skills/` w repozytorium. W claude.ai skill dodaje się
w ustawieniach jako plik ZIP z katalogiem skilla.

Skill nie narzuca stylu ani frameworka. Fakty Twojego projektu (identyfikacja, tokeny, progi) mają pierwszeństwo:
zapisz je w `CLAUDE.md` repozytorium.

## Licencja

MIT. Autor: [doner.cloud](https://doner.cloud/).
