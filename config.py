from pathlib import Path

# Pasta que será organizada (ajuste para o seu caminho)
BASE_DIR = Path.home() / "Downloads"

# Mapeamento de extensões para categorias
CATEGORIES = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".ppt", ".pptx"],
    "Vídeos": [".mp4", ".mkv", ".avi", ".mov"],
    "Música": [".mp3", ".wav", ".flac", ".aac"],
    "Compactados": [".zip", ".rar", ".7z"],
    "Executáveis": [".exe", ".msi"],
}
