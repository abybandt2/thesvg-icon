# Skill theSVG Icons

Универсальный skill для использования полного каталога [theSVG](https://thesvg.org) во frontend-проектах: логотипов брендов, флагов, криптовалют, блокчейн-проектов, cloud-сервисов, инструментов разработки и UI-иконок.

Основной `SKILL.md` написан на английском для совместимости с Claude Code, OpenAI Codex, Gemini CLI, Cursor, Windsurf, Copilot CLI и другими инструментами Agent Skills. Эта страница — русская инструкция по установке и использованию.

## Установка

Клонируйте репозиторий и запустите установщик из его корня:

```bash
git clone https://github.com/<owner>/thesvg-icons-skill.git
cd thesvg-icons-skill
```

Установка для конкретного агента:

```bash
python3 install.py --target codex
python3 install.py --target claude
python3 install.py --target agents
```

Установка во все поддерживаемые пользовательские каталоги:

```bash
python3 install.py --target all
```

Пути установки:

| Инструмент | Каталог |
| --- | --- |
| OpenAI Codex | `~/.codex/skills/thesvg-icons` |
| Claude Code | `~/.claude/skills/thesvg-icons` |
| Другие Agent Skills-инструменты | `~/.agents/skills/thesvg-icons` |

Для установки только в конкретный проект укажите его корень:

```bash
python3 install.py --target claude --root /путь/к/проекту
```

Существующая установка защищена от случайной перезаписи. Для обновления используйте `--force`.

## Использование

В Codex можно явно вызвать skill:

```text
Используй $thesvg-icons и добавь логотипы Bitcoin, Ethereum и Solana в React-проект.
```

В Claude Code и других агентах достаточно назвать theSVG или попросить добавить соответствующие иконки. Агент сам выберет пакет для текущего стека, найдёт slug и нужный вариант иконки.

## Поддерживаемые стеки

| Стек | Пакет |
| --- | --- |
| React / Next.js | `@thesvg/react` |
| Vue 3 | `@thesvg/vue` |
| Svelte | `@thesvg/svelte` |
| React Native | `@thesvg/react-native` |
| Raw SVG | `thesvg` |
| UI-иконки | `@thesvg/ui-react`, `@thesvg/ui-vue` или `@thesvg/ui-svelte` |

Каталог содержит криптовалютные и blockchain-иконки, включая Bitcoin, Ethereum, Solana, TON, XRP, Binance, Coinbase, MetaMask, Phantom, Ledger, Chainlink, Polygon и другие. Полный список доступен через поиск theSVG.

## Содержимое репозитория

- `SKILL.md` — канонические инструкции на английском для агентов.
- `README.md` — документация на английском.
- `README.ru.md` — документация на русском.
- `install.py` — безопасный установщик для Codex, Claude Code и других агентов.
- `agents/openai.yaml` — необязательные UI-метаданные для Codex.

## Лицензия

Файлы skill и установщик распространяются по [MIT License](LICENSE). Логотипы theSVG остаются товарными знаками их владельцев; соблюдайте правила использования брендов.
