"""Color-key a flat background."""
from __future__ import annotations

def cut(width: int, height: int, pixels: list[tuple[int, int, int]], tolerance: int = 12) -> list[int]:
    if width * height != len(pixels) or tolerance < 0:
        raise ValueError("bad image")
    key = pixels[0]
    mask = []
    for pixel in pixels:
        close = all(abs(channel - origin) <= tolerance for channel, origin in zip(pixel, key))
        mask.append(0 if close else 1)
    if not any(mask):
        raise ValueError("entire image was background")
    return mask

def main() -> None:
    print(cut(2, 1, [(0, 0, 0), (200, 10, 10)]))

if __name__ == "__main__":
    main()
