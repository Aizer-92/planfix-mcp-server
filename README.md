# 🚀 MCP Planfix Server - Готов к использованию

## ✅ Что уже настроено

1. ✅ **Репозиторий клонирован** в `projects/mcp-planfix/`
2. ✅ **Конфигурационные файлы созданы**:
   - `CURSOR_SETUP.md` - инструкция по настройке Cursor
   - `GITHUB_SETUP.md` - инструкция по созданию форка
   - `env_example` - пример файла с переменными окружения
   - `.cursorrules` - правила для работы с MCP

## 🔧 Следующие шаги

### 1. Получите API доступы Planfix
1. Войдите в ваш аккаунт Planfix
2. Перейдите в **Настройки → API**
3. Создайте новый API ключ
4. Запишите название аккаунта и API ключ

### 2. Настройте переменные окружения
```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"
cp env_example .env
```

Отредактируйте файл `.env`:
```env
PLANFIX_ACCOUNT=ваш-аккаунт
PLANFIX_API_KEY=ваш-api-ключ
```

### 3. Настройте MCP в Cursor
Откройте настройки Cursor (`Cmd+,`) и добавьте в раздел "MCP Servers":

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "python",
      "args": ["-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "ваш-аккаунт",
        "PLANFIX_API_KEY": "ваш-api-ключ"
      }
    }
  }
}
```

### 4. Создайте форк репозитория (опционально)
Следуйте инструкциям в файле `GITHUB_SETUP.md`

## 🛠️ Доступные инструменты

После настройки в Cursor будут доступны:

- 🔍 **search_tasks** - Поиск задач
- 👥 **search_contacts** - Поиск контактов  
- 📋 **list_projects** - Список проектов
- ✍️ **create_task** - Создание задач
- 🏗️ **create_project** - Создание проектов
- 👤 **add_contact** - Добавление контактов
- 📝 **add_comment** - Комментарии к задачам
- 📊 **get_reports** - Отчеты и аналитика

## 💡 Примеры использования

```
"Найди все активные задачи по проекту 'Сайт'"
"Создай задачу 'Исправить баг в API' для проекта ID 123"
"Покажи контакты компании 'ООО Пример'"
"Добавь комментарий к задаче 456: 'Тестирование завершено'"
"Создай отчет по времени за последнюю неделю"
```

## 📞 Поддержка

- 📖 **CURSOR_SETUP.md** - детальная настройка Cursor
- 🔧 **GITHUB_SETUP.md** - создание собственного форка
- 🌐 **Оригинальный репозиторий**: https://github.com/MalevichAI/mcp-planfix

---

**Статус**: Готов к использованию! Осталось только ввести ваши API доступы Planfix.