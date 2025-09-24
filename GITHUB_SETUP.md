# Настройка собственного GitHub репозитория

## 1. Создание форка на GitHub

1. Перейдите на https://github.com/MalevichAI/mcp-planfix
2. Нажмите кнопку **"Fork"** в правом верхнем углу
3. Выберите свой аккаунт в качестве владельца
4. Нажмите **"Create fork"**

## 2. Обновление удаленного репозитория

После создания форка обновите origin в локальном репозитории:

```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"

# Посмотреть текущий origin
git remote -v

# Обновить origin на ваш форк (замените YOUR_USERNAME на ваш GitHub логин)
git remote set-url origin https://github.com/YOUR_USERNAME/mcp-planfix.git

# Добавить upstream для синхронизации с оригинальным репозиторием
git remote add upstream https://github.com/MalevichAI/mcp-planfix.git

# Проверить результат
git remote -v
```

## 3. Обновление конфигурации Cursor

После создания форка обновите конфигурацию MCP сервера в Cursor:

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uvx",
      "args": [
        "--from", "git+https://github.com/YOUR_USERNAME/mcp-planfix@main",
        "planfix-server",
        "--account", "your-account-name",
        "--api-key", "your-api-key"
      ]
    }
  }
}
```

Или с переменными окружения:

```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uvx", 
      "args": [
        "--from", "git+https://github.com/YOUR_USERNAME/mcp-planfix@main",
        "planfix-server"
      ],
      "env": {
        "PLANFIX_ACCOUNT": "your-account-name",
        "PLANFIX_API_KEY": "your-api-key"
      }
    }
  }
}
```

## 4. Синхронизация с оригинальным репозиторием

Для получения обновлений из оригинального репозитория:

```bash
# Получить изменения из оригинального репозитория
git fetch upstream

# Переключиться на main ветку
git checkout main

# Объединить изменения
git merge upstream/main

# Отправить обновления в ваш форк
git push origin main
```

## 5. Персонализация

Обновите следующие файлы под себя:

### pyproject.toml
```toml
[project]
name = "planfix-mcp-server"
version = "1.0.0"
description = "MCP Server for Planfix integration"
authors = [
    {name = "Ваше Имя", email = "ваш.email@example.com"}
]

[project.urls]
Homepage = "https://github.com/YOUR_USERNAME/mcp-planfix"
Repository = "https://github.com/YOUR_USERNAME/mcp-planfix"
Issues = "https://github.com/YOUR_USERNAME/mcp-planfix/issues"
```

### README.md
Добавьте в начало файла информацию о том, что это ваш форк:

```markdown
# Planfix MCP Server (Personal Fork)

> Это персональный форк [MalevichAI/mcp-planfix](https://github.com/MalevichAI/mcp-planfix) 
> с дополнительными настройками и конфигурациями.

## Оригинальное описание:
```

## 6. Создание релизов

Для удобства обновлений создавайте теги версий:

```bash
# Создать тег версии
git tag -a v1.0.0 -m "Initial setup version"

# Отправить тег в репозиторий  
git push origin v1.0.0
```

## Готово! 🎉

Теперь у вас есть собственный форк репозитория, который вы можете:
- Настраивать под свои нужды
- Получать обновления из оригинального репозитория
- Использовать в конфигурации Cursor через uvx


