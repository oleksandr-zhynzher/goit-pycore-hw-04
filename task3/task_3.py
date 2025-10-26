import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def visualize_directory_structure(directory_path: Path, prefix: str = "", is_last: bool = True):
    try:
        connector = "┗ " if is_last else "┣ "
        
        name = directory_path.name
        
        if directory_path.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}📂 {name}{Style.RESET_ALL}")
            
            items = list(directory_path.iterdir())
            
            extension = "   " if is_last else "┃  "
            
            for index, item in enumerate(items):
                is_last_item = index == len(items) - 1
                visualize_directory_structure(item, prefix + extension, is_last_item)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}📜 {name}{Style.RESET_ALL}")
            
    except Exception as e:
        print(f"{Fore.RED}Помилка при обробці {directory_path}: {e}{Style.RESET_ALL}")


def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: Не вказано шлях до директорії.{Style.RESET_ALL}")
        sys.exit(1)
    
    directory_path_str = sys.argv[1]
    directory_path = Path(directory_path_str)
    
    if not directory_path.exists():
        print(f"{Fore.RED}Помилка: Шлях '{directory_path}' не існує.{Style.RESET_ALL}")
        sys.exit(1)
    
    if not directory_path.is_dir():
        print(f"{Fore.RED}Помилка: '{directory_path}' не є директорією.{Style.RESET_ALL}")
        sys.exit(1)
    
    try:
        items = list(directory_path.iterdir())
        
        for index, item in enumerate(items):
            is_last_item = index == len(items) - 1
            visualize_directory_structure(item, "", is_last_item)
            
    except Exception as e:
        print(f"{Fore.RED}Помилка при читанні директорії: {e}{Style.RESET_ALL}")
        sys.exit(1)


main()

