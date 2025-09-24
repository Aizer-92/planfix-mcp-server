# Настройка MCP Planfix в Cursor

## 1. Установка зависимостей

### Вариант А: Использование uv (рекомендуется)

```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"

# Установить uv если еще не установлен
curl -LsSf https://astral.sh/uv/install.sh | sh

# Установить зависимости
uv sync
```

### Вариант Б: Виртуальное окружение

```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"

# Создать виртуальное окружение
python3 -m venv venv

# Активировать окружение
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt
```

## 2. Настройка переменных окружения

1. Скопируйте файл `env_example` в `.env`:
```bash
cp env_example .env
```

2. Отредактируйте файл `.env` и укажите ваши данные:
```env
PLANFIX_ACCOUNT=your-account-name
PLANFIX_API_KEY=your-api-key
```

Получить API ключ можно в Planfix: Настройки → API → Создать новый ключ

## 3. Конфигурация MCP Server в Cursor

### Способ 1: Через настройки Cursor

1. Откройте настройки Cursor (`Cmd/Ctrl + ,`)
2. Найдите раздел "MCP Servers" 
3. Добавьте следующую конфигурацию:

### Для uv:
```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uv",
      "args": ["run", "python", "-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "your-account-name",
        "PLANFIX_API_KEY": "your-api-key"
      }
    }
  }
}
```

### Для виртуального окружения:
```json
{
  "mcp.servers": {
    "planfix": {
      "command": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix/venv/bin/python",
      "args": ["-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "your-account-name",
        "PLANFIX_API_KEY": "your-api-key"
      }
    }
  }
}
```

### Способ 2: Через переменные окружения

Если у вас уже настроен .env файл:

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "python",
      "args": ["-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"
    }
  }
}
```

## 4. Проверка работы

После настройки:
1. Перезапустите Cursor
2. В чате должны появиться инструменты Planfix
3. Попробуйте команду: "Найди активные задачи"

## Доступные инструменты

- 🔍 **search_tasks** - Поиск задач по критериям
- 👥 **search_contacts** - Поиск контактов и компаний
- 📋 **list_projects** - Список проектов
- ✍️ **create_task** - Создание новых задач
- 🏗️ **create_project** - Создание новых проектов
- 👤 **add_contact** - Добавление контактов
- 📝 **add_comment** - Добавление комментариев
- 📊 **get_reports** - Получение отчетов

## Устранение проблем

### Ошибка "command not found"
Проверьте что Python доступен в PATH:
```bash
python --version
```

### Ошибка подключения к API
1. Проверьте правильность API ключа
2. Убедитесь что аккаунт активен
3. Проверьте интернет соединение

### MCP сервер не отображается в Cursor
1. Проверьте синтаксис JSON конфигурации
2. Убедитесь что используете Cursor версии 0.42+
3. Проверьте логи в консоли разработчика (`Cmd/Ctrl + Shift + I`)

## Примеры использования

```
"Найди все задачи по проекту 'Веб-сайт'"
"Создай задачу 'Тестирование API' для проекта ID 123"  
"Покажи контакты компании 'ООО Рога и копыта'"
"Добавь комментарий к задаче 456: 'Работа завершена'"
```
