from collections.abc import Iterator
from pathlib import Path

def iter_matching_lines(
    path: Path,
    marker: str = "ERROR",
) -> Iterator[tuple[int, str]]:
    """Потоково выдаёт (номер_строки, текст) для строк с marker."""
    # utf-8-sig убирает BOM (Byte Order Mark), который иногда добавляет PS
    with path.open(encoding="utf-8-sig") as file:
        for line_number, line in enumerate(file, start=1):
            if marker in line:
                # yield позволяет читать файл построчно, не загружая его целиком в память. Боже, храни С++ с его утечками памяти...
                yield line_number, line.rstrip("\r\n")

if __name__ == "__main__":
    for number, text in iter_matching_lines(Path("task2_tools/app.log")):
        print(f"{number}: {text}")
