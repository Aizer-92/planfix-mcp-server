# 🔄 Перезапуск Cursor для применения изменений

## ✅ Исправление применено

**Проблема**: MCP сервер не мог найти модуль `dotenv` при запуске через `uv run`

**Решение**: Изменена конфигурация на использование прямого пути к Python из виртуального окружения

**Новая конфигурация**:
```json
"planfix": {
  "command": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix/.venv/bin/python",
  "args": ["-m", "src.planfix_server"],
  "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
  "env": {
    "PLANFIX_ACCOUNT": "megamindru", 
    "PLANFIX_API_KEY": "ae717f1bb8e41ab5e586dc1b2781240a"
  }
}
```

## 🚀 Что нужно сделать

1. **Полностью закройте Cursor** (`Cmd+Q`)
2. **Перезапустите Cursor**  
3. **Проверьте в настройках** что ошибки MCP исчезли
4. **Попробуйте в чате**:
   ```
   "Покажи мои проекты в Planfix"
   "Найди активные задачи" 
   "Создай тестовую задачу"
   ```

## 🛠️ Ожидаемые инструменты Planfix

После исправления должны появиться:
- `search_tasks` - поиск задач
- `search_contacts` - поиск контактов  
- `list_projects` - список проектов
- `create_task` - создание задач
- `create_project` - создание проектов
- `add_contact` - добавление контактов
- `add_comment` - комментарии
- `get_reports` - отчеты

## 🆘 Если проблема остается

Выполните диагностику:
```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix" 
.venv/bin/python -m src.planfix_server --help
```

Должна появиться справка по MCP серверу без ошибок.

