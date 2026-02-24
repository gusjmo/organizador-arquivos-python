from pathlib import Path
import shutil
from datetime import datetime

from config import BASE_DIR, CATEGORIES


def get_category(file_path: Path) -> str:
    """Descobre a categoria de um arquivo com base na extensão."""
    ext = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Outros"


def ensure_folder(folder_path: Path) -> None:
    """Garante que a pasta existe; se não existir, cria."""
    folder_path.mkdir(parents=True, exist_ok=True)


def move_file(file_path: Path, target_folder: Path) -> None:
    """Move o arquivo para a pasta alvo."""
    new_path = target_folder / file_path.name
    shutil.move(str(file_path), str(new_path))


def log_move(original: Path, destination: Path, log_file: Path) -> None:
    """Registra a movimentação em um arquivo de log."""
    timestamp = datetime.now().isoformat(timespec="seconds")
    with log_file.open("a", encoding="utf-8") as f:
        f.write(f"{timestamp};{original};{destination}\n")


def organize(base_dir: Path) -> None:
    """Organiza os arquivos da pasta base em subpastas por categoria."""
    log_file = base_dir / "organizer_log.csv"

    for item in base_dir.iterdir():
        if item.is_dir():
            # pula subpastas, para não ficar reorganizando tudo infinito
            continue

        category = get_category(item)
        target_folder = base_dir / category
        ensure_folder(target_folder)

        old_path = item
        move_file(item, target_folder)
        new_path = target_folder / item.name

        log_move(old_path, new_path, log_file)


def main():
    print(f"Organizando arquivos em: {BASE_DIR}")
    organize(BASE_DIR)
    print("Organização concluída!")


if __name__ == "__main__":
    main()
