# Исправление ошибки MCP конфигурации в Cursor

## ❌ Ошибка: "mcpServers must be an object"

Эта ошибка означает, что конфигурация MCP в настройках Cursor имеет неправильный формат.

## ✅ Решение

### 1. Найти файл настроек Cursor

Откройте глобальные настройки Cursor:
- **macOS**: `~/Library/Application Support/Cursor/User/settings.json`
- **Windows**: `%APPDATA%\Cursor\User\settings.json`

### 2. Правильная структура конфигурации

В файле `settings.json` должна быть такая структура:

```json
{
  "других-настройки": "...",
  "mcpServers": {
    "planfix": {
      "command": "uv",
      "args": ["run", "python", "-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "megamindru",
        "PLANFIX_API_KEY": "ae717f1bb8e41ab5e586dc1b2781240a",
        "PATH": "/Users/bakirovresad/.local/bin:$PATH"
      }
    }
  }
}
```

### 3. Альтернативный способ через UI

1. **Удалите текущую конфигурацию MCP** в настройках
2. В разделе **"MCP Tools"** нажмите **"Add Custom MCP"**
3. Заполните поля:
   - **Name**: `planfix`
   - **Command**: `uv`
   - **Args**: `["run", "python", "-m", "src.planfix_server"]`
   - **Working Directory**: `/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix`
   - **Environment Variables**:
     - `PLANFIX_ACCOUNT=megamindru`
     - `PLANFIX_API_KEY=ae717f1bb8e41ab5e586dc1b2781240a`
     - `PATH=/Users/bakirovresad/.local/bin:$PATH`

### 4. Проверка uv в PATH

Если проблема с uv, используйте абсолютный путь:

```json
{
  "mcpServers": {
    "planfix": {
      "command": "/Users/bakirovresad/.local/bin/uv",
      "args": ["run", "python", "-m", "src.planfix_server"],
      "cwd": "/Users/bakirovresad/Downloads/Reshad 1/projects/mcp-planfix",
      "env": {
        "PLANFIX_ACCOUNT": "megamindru",
        "PLANFIX_API_KEY": "ae717f1bb8e41ab5e586dc1b2781240a"
      }
    }
  }
}
```

## 🔧 Пошаговое исправление

1. **Закройте Cursor**
2. **Откройте файл настроек** или используйте UI
3. **Исправьте/добавьте конфигурацию MCP**
4. **Сохраните файл**
5. **Перезапустите Cursor**
6. **Проверьте в настройках**, что ошибки исчезли


