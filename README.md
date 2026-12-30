# Userbot Modules Skill

Скилл Codex для создания, чтения, проверки и переноса Python-модулей Telegram-юзерботов. Для работы со скриптами нужен Python 3.10+.

| Клиент | Аргумент | Шаблон |
|---|---|---|
| Heroku Userbot | heroku | [loader.Module](assets/hikka_heroku.py) |
| Hikka | hikka | [loader.Module](assets/hikka_heroku.py) |
| MCUB (hairpin01/MCUB-fork) | mcub | [ModuleBase](assets/mcub.py) |
| FoxUserbot | fox | [Pyrogram](assets/fox.py) |

## Установка в Codex

Для новой установки выполни в PowerShell

```powershell
git clone https://github.com/koteey/userbot-modules-skill.git "$HOME/.codex/skills/userbot-modules"
```

Открой новый чат и напиши «$userbot-modules создай команду подсчёта символов для всех четырёх платформ».

## Скрипты

Из корня репозитория создай пример подсчёта слов, посмотри код и проверь формат

```sh
python -B scripts/module.py new mcub wordcount.py
python -B scripts/module.py read wordcount.py --limit 40
python -B scripts/module.py check wordcount.py --target mcub
```

Для другого клиента замени mcub в обеих командах на аргумент из таблицы. Проверка статическая. Перед установкой изучи код и проверь совместимость с версией своего клиента.

[Инструкции скилла](SKILL.md) · [Heroku и Hikka](references/hikka-heroku.md) · [MCUB](references/mcub.md) · [FoxUserbot](references/fox.md) · [Лицензия Pyflakes](scripts/pyflakes/LICENSE)
