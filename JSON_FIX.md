# 🔧 Исправление JSON синтаксической ошибки

## ❌ Ошибка: "JSON syntax error: Unexpected non-whitespace character"

Эта ошибка означает, что в файле настроек Cursor есть синтаксическая ошибка JSON (лишняя запятая, неправильные кавычки, и т.д.)

## ✅ Быстрое решение

### 1. Найти и открыть файл настроек

```bash
# Откройте файл настроек Cursor
open "~/Library/Application Support/Cursor/User/settings.json"
```

### 2. Проверить правильность JSON

Файл должен выглядеть ТАК (обратите внимание на запятые!):

```json
{
  "editor.fontSize": 14,
  "workbench.colorTheme": "Dark+ (default dark)",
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

### 3. Типичные ошибки JSON:

❌ **Лишняя запятая после последнего элемента**:
```json
{
  "key": "value",  ← Убрать эту запятую!
}
```

❌ **Отсутствующие кавычки**:
```json
{
  key: "value"  ← Должно быть "key": "value"
}
```

❌ **Неправильные кавычки**:
```json
{
  'key': 'value'  ← Должно быть "key": "value"  
}
```

### 4. Проверить JSON онлайн

Если не можете найти ошибку:
1. Скопируйте весь содержимый файла settings.json
2. Вставьте на https://jsonlint.com/
3. Исправьте найденные ошибки

### 5. Безопасный способ - сбросить настройки MCP

Если ничего не помогает, удалите всю секцию mcpServers:

1. Откройте settings.json
2. Найдите и удалите весь блок:
```json
"mcpServers": {
  ...весь этот блок...
},
```
3. Сохраните файл
4. Перезапустите Cursor
5. Добавьте MCP конфигурацию заново через UI

## 🚀 Готовая команда для быстрого исправления

Выполните в терминале:
```bash
# Сделать бэкап текущих настроек
cp "~/Library/Application Support/Cursor/User/settings.json" "~/Library/Application Support/Cursor/User/settings.json.backup"

# Проверить JSON файл
python3 -m json.tool "~/Library/Application Support/Cursor/User/settings.json"
```

Если команда выдаст ошибку - значит JSON поврежден и нужно исправить.


