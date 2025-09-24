# Planfix MCP Server - Personal Fork

> Это персональный форк [MalevichAI/mcp-planfix](https://github.com/MalevichAI/mcp-planfix) с дополнительными настройками и конфигурациями.

## 🚀 Быстрая установка в Cursor

### Через uvx (рекомендуется)

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uvx",
      "args": [
        "--from", "git+https://github.com/Aizer-92/planfix-mcp-server@main",
        "planfix-server",
        "--account", "ваш-аккаунт",
        "--api-key", "ваш-api-ключ"
      ]
    }
  }
}
```

### С переменными окружения

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uvx",
      "args": [
        "--from", "git+https://github.com/Aizer-92/planfix-mcp-server@main",
        "planfix-server"
      ],
      "env": {
        "PLANFIX_ACCOUNT": "ваш-аккаунт",
        "PLANFIX_API_KEY": "ваш-api-ключ"
      }
    }
  }
}
```

## 🛠️ Доступные инструменты

- `list_employees` - Список сотрудников
- `list_tasks` - Поиск задач
- `list_contacts` - Поиск контактов
- `list_projects` - Список проектов
- `get_contact_details` - Детали контакта
- `create_task` - Создание задач
- `create_project` - Создание проектов
- И другие...

## 💡 Примеры использования

```
"Покажи список всех сотрудников в Planfix"
"Найди активные задачи по проекту 'Разработка'"
"Создай задачу 'MCP интеграция работает!'"
"Покажи контакты компании"
```

## 🔑 Получение API ключей Planfix

1. Войдите в ваш аккаунт Planfix
2. Перейдите в **Настройки → API**
3. Создайте новый API ключ
4. Запишите название аккаунта и API ключ

## 📈 Версии

- **v1.0.2** - Персональный форк с исправлениями
- **v1.0.1** - Базовая версия из оригинального репозитория

## 🔗 Ссылки

- [Оригинальный репозиторий](https://github.com/MalevichAI/mcp-planfix)
- [Документация Planfix API](https://planfix.com/docs/api/)

---

**Готов к использованию через uvx!**
