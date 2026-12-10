"""Write Mom's most repeated line to /output/entry.txt."""

import os

LINE = (
    "Nak, udah makan belum? Jangan bilang nanti—ada rendang di kulkas, "
    "panaskan, jangan beli di luar; Tupperware tutup hijaunya bawa pulang, itu satu set."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
