def get_cats_info(path):
    cats_list = []
    
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                parts = line.split(',')
                
                if len(parts) == 3:
                    cat_info = {
                        "id": parts[0].strip(),
                        "name": parts[1].strip(),
                        "age": parts[2].strip()
                    }
                    cats_list.append(cat_info)
                else:
                    print(f"Попередження: Некоректний формат рядка: {line}")
                    
    except FileNotFoundError:
        print(f"Помилка: Файл '{path}' не знайдено")
    except Exception as e:
        print(f"Помилка при читанні файлу: {e}")
    
    return cats_list



print(get_cats_info("./task2/cats_file.txt"))

