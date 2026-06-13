from fpdf import FPDF
from pathlib import Path

pdf = FPDF()
pdf.add_page()

# Windows 用微软雅黑，其他系统自行调整路径
font_path = "C:/Windows/Fonts/simsun.ttc"
pdf.add_font(fname=font_path, collection_font_number=0)

pdf.set_font("simsun", size=14)
pdf.multi_cell(
    w=0,
    text="天地玄黄 宇宙洪荒 日月盈昃 辰宿列张\n寒来暑往 秋收冬藏 闰余成岁 律吕调阳\n\n用Python生成PDF文件，测试中文字体显示效果。",
)

pdf.output("sample.pdf")
