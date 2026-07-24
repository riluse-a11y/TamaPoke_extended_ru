#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор кириллического шрифта 5x7 для форка TamaPokeRU.

Берёт оригинальный glcdfont.h из библиотеки GFX Library for Arduino
(классический шрифт Adafruit: 256 глифов по 5 байт-колонок, бит 0 = верхняя
строка) и заменяет глифы 0xC0-0xFF на кириллицу в раскладке CP1251
(А-Я = 0xC0-0xDF, а-я = 0xE0-0xFF). Буквы, совпадающие по начертанию с
латиницей (А, В, Е, К, М, Н, О, Р, С, Т, Х, а, е, о, р, с, у, х),
копируются из латинских глифов того же шрифта.

Использование:
    python make_ru_font.py <путь к оригинальному glcdfont.h> <куда писать>
    python make_ru_font.py --preview   # показать все глифы ASCII-артом
"""
import re
import sys
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# --- кастомные глифы: 7 строк по 5 символов, X = пиксель -------------------
G = {
    'Б': ["XXXXX",
          "X....",
          "X....",
          "XXXX.",
          "X...X",
          "X...X",
          "XXXX."],
    'Г': ["XXXXX",
          "X....",
          "X....",
          "X....",
          "X....",
          "X....",
          "X...."],
    'Д': [".XXX.",
          ".X.X.",
          ".X.X.",
          ".X.X.",
          ".X.X.",
          "XXXXX",
          "X...X"],
    'Ж': ["X.X.X",
          "X.X.X",
          "X.X.X",
          ".XXX.",
          "X.X.X",
          "X.X.X",
          "X.X.X"],
    'З': [".XXX.",
          "X...X",
          "....X",
          "..XX.",
          "....X",
          "X...X",
          ".XXX."],
    'И': ["X...X",
          "X...X",
          "X..XX",
          "X.X.X",
          "XX..X",
          "X...X",
          "X...X"],
    'Й': [".X.X.",
          "..X..",
          "X...X",
          "X..XX",
          "X.X.X",
          "XX..X",
          "X...X"],
    'Л': ["..XXX",
          ".X..X",
          ".X..X",
          ".X..X",
          ".X..X",
          ".X..X",
          "X...X"],
    'П': ["XXXXX",
          "X...X",
          "X...X",
          "X...X",
          "X...X",
          "X...X",
          "X...X"],
    'У': ["X...X",
          "X...X",
          "X...X",
          ".XXXX",
          "....X",
          "X...X",
          ".XXX."],
    'Ф': ["..X..",
          ".XXX.",
          "X.X.X",
          "X.X.X",
          ".XXX.",
          "..X..",
          "..X.."],
    'Ц': ["X..X.",
          "X..X.",
          "X..X.",
          "X..X.",
          "X..X.",
          "XXXXX",
          "....X"],
    'Ч': ["X...X",
          "X...X",
          "X...X",
          ".XXXX",
          "....X",
          "....X",
          "....X"],
    'Ш': ["X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "XXXXX"],
    'Щ': ["X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "XXXXX",
          "....X"],
    'Ъ': ["XX...",
          ".X...",
          ".X...",
          ".XXX.",
          ".X..X",
          ".X..X",
          ".XXX."],
    'Ы': ["X...X",
          "X...X",
          "X...X",
          "XX..X",
          "X.X.X",
          "X.X.X",
          "XX..X"],
    'Ь': ["X....",
          "X....",
          "X....",
          "XXXX.",
          "X...X",
          "X...X",
          "XXXX."],
    'Э': [".XXX.",
          "X...X",
          "....X",
          "..XXX",
          "....X",
          "X...X",
          ".XXX."],
    'Ю': ["X..X.",
          "X.X.X",
          "X.X.X",
          "XXX.X",
          "X.X.X",
          "X.X.X",
          "X..X."],
    'Я': [".XXXX",
          "X...X",
          "X...X",
          ".XXXX",
          "..X.X",
          ".X..X",
          "X...X"],
    'б': ["..XXX",
          ".X...",
          "X....",
          "XXXX.",
          "X...X",
          "X...X",
          ".XXX."],
    'в': [".....",
          ".....",
          "XXXX.",
          "X...X",
          "XXXX.",
          "X...X",
          "XXXX."],
    'г': [".....",
          ".....",
          "XXXXX",
          "X....",
          "X....",
          "X....",
          "X...."],
    'д': [".....",
          ".....",
          ".XXX.",
          ".X.X.",
          ".X.X.",
          "XXXXX",
          "X...X"],
    'ж': [".....",
          ".....",
          "X.X.X",
          ".XXX.",
          "..X..",
          ".XXX.",
          "X.X.X"],
    'з': [".....",
          ".....",
          ".XXX.",
          "....X",
          "..XX.",
          "....X",
          ".XXX."],
    'и': [".....",
          ".....",
          "X...X",
          "X..XX",
          "X.X.X",
          "XX..X",
          "X...X"],
    'й': [".X.X.",
          "..X..",
          "X...X",
          "X..XX",
          "X.X.X",
          "XX..X",
          "X...X"],
    'к': [".....",
          ".....",
          "X...X",
          "X..X.",
          "XXX..",
          "X..X.",
          "X...X"],
    'л': [".....",
          ".....",
          "..XXX",
          ".X..X",
          ".X..X",
          ".X..X",
          "X...X"],
    'м': [".....",
          ".....",
          "X...X",
          "XX.XX",
          "X.X.X",
          "X...X",
          "X...X"],
    'н': [".....",
          ".....",
          "X...X",
          "X...X",
          "XXXXX",
          "X...X",
          "X...X"],
    'п': [".....",
          ".....",
          "XXXXX",
          "X...X",
          "X...X",
          "X...X",
          "X...X"],
    'т': [".....",
          ".....",
          "XXXXX",
          "..X..",
          "..X..",
          "..X..",
          "..X.."],
    'ф': ["..X..",
          ".XXX.",
          "X.X.X",
          "X.X.X",
          ".XXX.",
          "..X..",
          "..X.."],
    'ц': [".....",
          ".....",
          "X..X.",
          "X..X.",
          "X..X.",
          "XXXXX",
          "....X"],
    'ч': [".....",
          ".....",
          "X...X",
          "X...X",
          ".XXXX",
          "....X",
          "....X"],
    'ш': [".....",
          ".....",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "XXXXX"],
    'щ': [".....",
          ".....",
          "X.X.X",
          "X.X.X",
          "X.X.X",
          "XXXXX",
          "....X"],
    'ъ': [".....",
          ".....",
          "XX...",
          ".X...",
          ".XXX.",
          ".X..X",
          ".XXX."],
    'ы': [".....",
          ".....",
          "X...X",
          "X...X",
          "XX..X",
          "X.X.X",
          "XX..X"],
    'ь': [".....",
          ".....",
          "X....",
          "X....",
          "XXXX.",
          "X...X",
          "XXXX."],
    'э': [".....",
          ".....",
          ".XXX.",
          "....X",
          "..XXX",
          "....X",
          ".XXX."],
    'ю': [".....",
          ".....",
          "X..X.",
          "X.X.X",
          "XXX.X",
          "X.X.X",
          "X..X."],
    'я': [".....",
          ".....",
          ".XXXX",
          "X...X",
          ".XXXX",
          ".X..X",
          "X...X"],
}

# буквы, совпадающие с латиницей: берём готовый глиф из оригинального шрифта
LATIN = {
    'А': 'A', 'В': 'B', 'Е': 'E', 'К': 'K', 'М': 'M', 'Н': 'H', 'О': 'O',
    'Р': 'P', 'С': 'C', 'Т': 'T', 'Х': 'X',
    'а': 'a', 'е': 'e', 'о': 'o', 'р': 'p', 'с': 'c', 'у': 'y', 'х': 'x',
}

ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюя"


def rows_to_cols(rows):
    """7 строк по 5 символов -> 5 байт-колонок (бит 0 = верх)."""
    cols = []
    for c in range(5):
        b = 0
        for r in range(7):
            if rows[r][c] == 'X':
                b |= 1 << r
        cols.append(b)
    return cols


def cols_to_rows(cols):
    return ["".join('X' if cols[c] & (1 << r) else '.' for c in range(5))
            for r in range(7)]


def parse_font(path):
    data = open(path, encoding="utf-8", errors="replace").read()
    body = data[data.index('{') + 1:data.index('}')]
    vals = [int(x, 16) for x in re.findall(r'0x[0-9A-Fa-f]{2}', body)]
    assert len(vals) == 256 * 5, f"ожидалось 1280 байт, найдено {len(vals)}"
    return data, vals


def build_glyphs(vals):
    """Возвращает dict: код CP1251 -> 5 байт-колонок."""
    out = {}
    for i, ch in enumerate(ALPHABET):
        code = 0xC0 + i
        if ch in LATIN:
            src = ord(LATIN[ch])
            out[code] = vals[src * 5:src * 5 + 5]
        else:
            out[code] = rows_to_cols(G[ch])
    return out


def preview(vals):
    glyphs = build_glyphs(vals)
    for i in range(0, 64, 8):
        block = [glyphs[0xC0 + i + j] for j in range(8)]
        names = [ALPHABET[i + j] for j in range(8)]
        print("   ".join(f"  {n}  " for n in names))
        arts = [cols_to_rows(g) for g in block]
        for r in range(7):
            print("   ".join(arts[j][r] for j in range(8)))
        print()


def patch(src_path, dst_path):
    data, vals = parse_font(src_path)
    glyphs = build_glyphs(vals)
    for code, cols in glyphs.items():
        vals[code * 5:code * 5 + 5] = cols
    lines = []
    for ch in range(256):
        b = vals[ch * 5:ch * 5 + 5]
        lines.append("\t\t" + ", ".join(f"0x{x:02X}" for x in b) + ",")
    head = data[:data.index('{') + 1]
    tail = data[data.index('}'):]
    note = ("\n\t\t// TamaPokeRU: 0xC0-0xFF заменены на кириллицу CP1251,\n"
            "\t\t// сгенерировано tools/make_ru_font.py\n")
    open(dst_path, "w", encoding="utf-8", newline="\n").write(
        head + note + "\n".join(lines) + "\n" + tail)
    print(f"OK: {dst_path}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        src = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
            HERE, "..", "..", "..", "Documents", "Arduino", "libraries",
            "GFX_Library_for_Arduino", "src", "font", "glcdfont.h")
        _, vals = parse_font(src)
        preview(vals)
    else:
        patch(sys.argv[1], sys.argv[2])
