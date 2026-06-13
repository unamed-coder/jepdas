from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.pdf_generator import PDFGenerator


def test_generate_report():
    gen = PDFGenerator()
    output = BASE_DIR / "tests" / "files" / "output_test.pdf"
    gen.pdf.add_page()
    gen.multi_cell(
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    )
    gen.multi_cell("天地玄黄 宇宙洪荒 日月盈昃 辰宿列张 寒来暑往 秋收冬藏")
    gen.output(output)

    assert output.exists()


if __name__ == "__main__":
    test_generate_report()
