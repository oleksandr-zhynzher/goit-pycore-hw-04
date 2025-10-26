def total_salary(path):
    total = 0
    count = 0
    
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split(',')

            if len(parts) != 2:
                raise ValueError(f"Неправильний формат рядка: {line}")
            
            salary = float(parts[1].strip())
            total += salary
            count += 1
             
    
    if count == 0:
        raise ValueError("Файл не містить валідних даних про зарплати")
    
    average = total / count
    
    return (total, average)

try:
    total, average = total_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
except Exception as e:
    print(f"Не вдалося виконати операцію: {e}")



