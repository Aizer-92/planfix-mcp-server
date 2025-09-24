#!/usr/bin/env python3
"""
Тест получения списка сотрудников из Planfix через MCP сервер
"""
import asyncio
import json
import os
import sys

# Добавляем путь к src
sys.path.append('src')

async def test_list_employees():
    """Тестирует получение списка сотрудников"""
    
    # Установка переменных окружения
    os.environ['PLANFIX_ACCOUNT'] = 'megamindru'
    os.environ['PLANFIX_API_KEY'] = 'ae717f1bb8e41ab5e586dc1b2781240a'
    
    try:
        print("=== Тестирование списка сотрудников Planfix ===")
        
        # Импортируем компоненты MCP сервера
        from planfix_server import list_employees
        
        print("📋 Получаем список сотрудников...")
        
        # Вызываем функцию получения сотрудников
        result = await list_employees(limit=10)
        
        print("✅ Данные получены!")
        print(f"Результат: {result}")
        
        # Парсим JSON если это строка
        if isinstance(result, str):
            try:
                data = json.loads(result)
                print(f"\n📊 Найдено записей: {len(data) if isinstance(data, list) else 'N/A'}")
                
                # Выводим первых 5 записей
                if isinstance(data, list) and data:
                    print("\n👥 Список сотрудников:")
                    for i, employee in enumerate(data[:5]):
                        if isinstance(employee, dict):
                            name = employee.get('name', 'Без имени')
                            emp_id = employee.get('id', 'Без ID')
                            email = employee.get('email', 'Нет email')
                            print(f"{i+1}. {name} (ID: {emp_id}, Email: {email})")
                        else:
                            print(f"{i+1}. {employee}")
                            
                    if len(data) > 5:
                        print(f"... и еще {len(data) - 5} сотрудников")
                else:
                    print("Данные имеют неожиданный формат:")
                    print(data)
                    
            except json.JSONDecodeError:
                print("Результат не является JSON:")
                print(result)
        else:
            print(f"Результат: {result}")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_list_employees())
