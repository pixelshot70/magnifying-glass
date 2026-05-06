import subprocess
import sys

def install(package):
    print(f"--- Установка {package} ---")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

libraries = [
    "PyQt6",
    "mss",
    "Pillow"
]

if __name__ == "__main__":
    print("Начинаю установку библиотек для Лупы...")
    for lib in libraries:
        try:
            install(lib)
        except Exception as e:
            print(f"Ошибка при установке {lib}: {e}")
    
    print("\n[ГОТОВО] Все библиотеки установлены. Теперь можно запускать основной файл лупы!")