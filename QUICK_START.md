# 🚀 Быстрый старт MCP Planfix Server

## ✅ Готово
- ✅ Репозиторий склонирован в `projects/mcp-planfix/`
- ✅ Конфигурация подготовлена
- ✅ Инструкции созданы

## 🎯 Что нужно сделать сейчас

### 1. Получить API доступы Planfix (5 минут)
1. Войти в Planfix → **Настройки → API**  
2. **Создать новый ключ**
3. Записать **название аккаунта** и **API ключ**

### 2. Настроить переменные (2 минуты)
```bash
cd "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix"
cp env_example .env
# Отредактировать .env файл
```

### 3. Установить зависимости (3 минуты)
```bash
# Вариант А: uv (рекомендуется)
curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync

# Вариант Б: виртуальное окружение
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Настроить Cursor (5 минут)
Открыть настройки Cursor (`Cmd+,`) → **"MCP Servers"** → добавить:

**Для uv:**
```json
{
  "mcp.servers": {
    "planfix": {
      "command": "uv", 
      "args": ["run", "python", "-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "ваш-аккаунт",
        "PLANFIX_API_KEY": "ваш-ключ"
      }
    }
  }
}
```

**Для venv:**
```json
{
  "mcp.servers": {
    "planfix": {
      "command": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix/venv/bin/python",
      "args": ["-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix", 
      "env": {
        "PLANFIX_ACCOUNT": "ваш-аккаунт",
        "PLANFIX_API_KEY": "ваш-ключ"
      }
    }
  }
}
```

### 5. Перезапустить Cursor и проверить

Попробовать в чате:
```
"Найди активные задачи в Planfix"
```

---

## 📚 Полная документация
- **CURSOR_SETUP.md** - подробная настройка
- **GITHUB_SETUP.md** - создание своего форка  
- **README.md** - общая информация

## 🆘 Проблемы?
1. Проверить правильность API ключей
2. Убедиться что Cursor 0.42+
3. Проверить логи: `Cmd+Shift+I` → Console


