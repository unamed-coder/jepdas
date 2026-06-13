from fontTools.ttLib import TTFont
from pathlib import Path


def test_font_availability(font_name):
    font = TTFont(str(Path(__file__).parent.parent / "assets" / "fonts" / font_name))
    cmap = font.getBestCmap()

    # 检查是否包含中文字符
    test_chars = "天地玄黄宇宙洪荒日月盈昃辰宿列张寒来暑往秋收冬藏"
    for char in test_chars:
        code_point = ord(char)
        has_char = code_point in cmap  # pyright: ignore[reportOperatorIssue]
        print(f"U+{code_point:04X} '{char}': {'exist' if has_char else 'not exist'} ")


if __name__ == "__main__":
    test_font_availability("simfang.ttf")
    test_font_availability("simhei.ttf")
