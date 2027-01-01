import os

def detect_encoding_and_clean(raw_bytes):
    """
    Определяет кодировку по BOM-метке и возвращает (кодировку, байты без BOM).
    """
    # Проверяем от старших кодировок к младшим (чтобы 32-битные не спутать с 16-битными)
    if raw_bytes.startswith(b'\xef\xbb\xbf'):
        return 'utf-8-sig', raw_bytes[3:]
    if raw_bytes.startswith(b'\xff\xfe\x00\x00'):
        return 'utf-32-le', raw_bytes[4:]
    if raw_bytes.startswith(b'\x00\x00\xfe\xff'):
        return 'utf-32-be', raw_bytes[4:]
    if raw_bytes.startswith(b'\xff\xfe'):
        return 'utf-16-le', raw_bytes[2:]
    if raw_bytes.startswith(b'\xfe\xff'):
        return 'utf-16-be', raw_bytes[2:]
    
    # Если BOM нет, значит это обычный utf-8 
    return 'utf-8', raw_bytes


folder = os.path.dirname(__file__)

for filename in os.listdir(folder):
    if not filename.endswith(".txt"):
        continue

    filepath = os.path.join(folder, filename)

    # 1. Читаем сырые байты
    with open(filepath, "rb") as file:
        raw_bytes = file.read()

    # 2. Через распаковку определяем кодировку
    encoding, clean_bytes = detect_encoding_and_clean(raw_bytes)

    # 3. Декодируем байты 
    text = clean_bytes.decode(encoding)

    # 4. Перезаписываем файл в чистый utf-8
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(text)

    print(f"Файл '{filename}' успешно конвертирован из {encoding} в utf-8")