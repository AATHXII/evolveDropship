# Evolve Library — база знаний

Приватный репозиторий **Evolve Library**: полная база знаний по дропшиппингу и DTC-брендам.

- **9 курсов / 493 урока** — полные JSON-данные (заметки + транскрипты) в `raw/`
- **6 структурированных playbook’ов** — синтезированные русские гайды по ключевым системам Evolve
- **Каталог и поиск** — `TOC.md` и CLI-инструмент `search_kb.py`

## Быстрая навигация

| Файл | О чём |
|---|---|
| [00-MASTER-PLAYBOOK.md](./00-MASTER-PLAYBOOK.md) | Главная операционная система Evolve ($0 → $100k/мес → $100k/день) |
| [01-product-selection-and-scamper.md](./01-product-selection-and-scamper.md) | Отбор продукта и SCAMPER |
| [02-desires-sophistication-avatars.md](./02-desires-sophistication-avatars.md) | Желания, Market Sophistication, аватары |
| [03-offers-finance-supply-chain.md](./03-offers-finance-supply-chain.md) | Офферы, финансы, supply chain |
| [04-creative-strategy-and-copywriting.md](./04-creative-strategy-and-copywriting.md) | Креативная стратегия и копирайтинг |
| [05-media-buying-andromeda-q4-ops.md](./05-media-buying-andromeda-q4-ops.md) | Медиабаинг, Andromeda, Q4-операции |
| [TOC.md](./TOC.md) | Полный каталог всех 9 курсов / 493 уроков |

## Курсы в `raw/`

`origins` · `evolve` · `copywriting` · `q4` · `finance` · `supply` · `dubai` · `yap` · `archive`

Индекс и служебные файлы: `raw/_index.json`, `raw/_files.json`, `raw/_linkmap.json`.

## Поиск по базе

Из корня репозитория:

```bash
# Поиск по всем 493 урокам
python3 search_kb.py --query "SCAMPER"

# Оглавление всех курсов (или одного)
python3 search_kb.py --toc
python3 search_kb.py --toc origins

# Все уроки модуля
python3 search_kb.py --module origins 4

# Один урок (курс, модуль, урок)
python3 search_kb.py --lesson origins 4 6
```

Дополнительно: `-c/--course` фильтрует поиск по курсу, `-n/--limit` ограничивает число результатов.
