# Визуализатор зависимостей с помощью графа (Rust / Cargo)
## Вариант практики №14
Инструмент для получения прямых зависимостей Rust-пакетов (формат Cargo)  
и визуализации графа в формате Mermaid.

## Использование

1. Установить Node.js  
2. Установить Mermaid CLI:
```bash
npm install -g @mermaid-js/mermaid-cli
```
3. Настроить `config.json`  
4. Запустить:
```bash
python main.py
```
SVG-файл будет сохранён по пути, указанному в параметре `output`.

---

## Конфигурация (`config.json`)

Пример:

```json
{
  "package_name": "serde",
  "repo": "https://raw.githubusercontent.com/serde-rs/serde/v1.0.197/Cargo.toml",
  "repo_mode": "remote",
  "version": "1.0.197",
  "output": "graph.svg"
}
```

## Параметры
| Параметр       | Описание                                   |
|----------------|---------------------------------------------|
| `package_name` | Имя анализируемого пакета                  |
| `repo`         | Путь к Cargo.toml (локальный или raw GitHub) |
| `repo_mode`    | `remote` / `local`                         |
| `version`      | Версия пакета                              |
| `output`       | Имя выходного SVG-файла                    |

## Как строить графы для других пакетов
Найдите пакет на crates.io
Перейдите по ссылке Repository
В GitHub → Tags выберите нужную версию
Найдите соответствующий Cargo.toml (иногда в подкаталоге)
Нажмите Raw и скопируйте ссылку
Вставьте ссылку в repo
Обновите package_name и version
Пример для Tokio:

```json
{
  "package_name": "tokio",
  "repo": "https://raw.githubusercontent.com/tokio-rs/tokio/v1.35.1/tokio/Cargo.toml",
  "repo_mode": "remote",
  "version": "1.35.1",
  "output": "tokio.svg"
}
```





