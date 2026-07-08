import datetime
from pathlib import Path
import sys

BASE_DIR = Path(__file__).parent.parent
sys.path.insert(0, str(BASE_DIR))

from fpdf import FPDF

import services.utils as utils
from services.utils import Fee, Client

from typing import List, Optional


# TODO: remove ALL hard-encoded strings
class PDFGenerator:
    """
    A batch payment notice PDF generator.
    """

    def __init__(self) -> None:
        self.primary_font_dir = utils.get_font_asset("SourceHanSerifCN")
        self.primary_bold_font_dir = utils.get_font_asset("SourceHanSerifCN", "B")
        self.primary_font_class_name = "SHSerif"

        self.secondary_font_dir = utils.get_font_asset("SourceHanSansSC")
        self.secondary_bold_font_dir = utils.get_font_asset("SourceHanSansSC", "B")
        self.secondary_font_class_name = "SHSans"

        self.__clients: List[Client] = []

    def _fees_to_list(self, client: Client) -> List[List[str]]:
        return [
            [
                fee.name,
                f"{fee.interval_start.isoformat()}至{fee.interval_end.isoformat()}",
                str(fee.reading_start),
                str(fee.reading_end),
                str(fee.reading_diff),
                str(fee.unit_price),
                str(fee.current_amount),
                str(fee.past_arrears),
                str(fee.amount_due),
            ]
            for fee in client.fees
        ]

    def add_client(self, new_client: Client) -> None:
        """
        Add a client item to the end.
        """
        for client in self.__clients:
            if client.unit_number == new_client.unit_number:
                raise ValueError(
                    f"unit number '{new_client.unit_number}' is already assigned to another client"
                )
        self.__clients.append(new_client)

    def del_client(self, unit_number: str) -> bool:
        """
        Delete a client with specific unit number.
        """
        client = next(
            (client for client in self.__clients if client.unit_number == unit_number),
            None,
        )
        if client:
            self.__clients.remove(client)
            return True
        else:
            return False

    def get_client(self, unit_number: str) -> Optional[Client]:
        """
        Get a client with specific unit number.
        """
        return next(
            (client for client in self.__clients if client.unit_number == unit_number),
            None,
        )

    def has_client(self, unit_number: str) -> bool:
        """
        Check whether a client with the given unit number exists.
        """
        return any(client.unit_number == unit_number for client in self.__clients)

    def output(
        self,
        output_dir: str,
        expiration_date: Optional[datetime.date] = None,
        single_file: bool = False,
    ) -> None:
        """
        Output payment notices.

        Args:
            output_dir: the directory to output.
            expiration_date: the expiration date in formatted strings. If not provided, use today.
            single_file: merge multiple payment notices into a single PDF file.
        """
        if not expiration_date:
            expiration_date = datetime.date.today()

        if single_file:
            raise NotImplementedError
        else:
            for client in self.__clients:
                fpdf = FPDF(orientation="L")

                fpdf.add_font(self.primary_font_class_name, fname=self.primary_font_dir)
                fpdf.add_font(
                    self.primary_font_class_name,
                    fname=self.primary_bold_font_dir,
                    style="B",
                )
                fpdf.add_font(
                    self.secondary_font_class_name, fname=self.secondary_font_dir
                )
                fpdf.add_font(
                    self.secondary_font_class_name,
                    fname=self.secondary_bold_font_dir,
                    style="B",
                )

                fpdf.add_page()

                # title
                fpdf.set_font(self.primary_font_class_name, size=20)
                fpdf.cell(w=0, h=20, text="物业服务缴费通知书", align="C")
                fpdf.ln()

                # body
                fpdf.set_font(self.secondary_font_class_name, size=13)
                fpdf.multi_cell(
                    w=0,
                    text="尊敬的客户：\n您好！感谢您一直以来对商场运营的支持与配合。截至{}年{}月{}日，您名下位于嘉信市广场的一期物业，已产生以下物业服务费。为确保项目物业服务的持续优质开展，也基于您应履行的法定义务，烦请您于受到本单之日起5日内，按照附件所列缴费方主缴清对应的款项。若您已付清费用，清忽略本通知并联系我司核对。".format(
                        expiration_date.year, expiration_date.month, expiration_date.day
                    ),
                )
                fpdf.ln()
                fpdf.cell(w=0, text="佛山金思远商业管理责任有限公司", align="R")
                fpdf.ln()
                today = datetime.date.today()
                fpdf.cell(
                    w=0, text=f"{today.year}年{today.month}月{today.day}日", align="R"
                )
                fpdf.ln()

                # table
                client_table = self._fees_to_list(client)
                client_table.insert(
                    0,
                    [
                        "费用项目",
                        "费用区间",
                        "上次读数",
                        "本次读数",
                        "用量",
                        "单价",
                        "本期费用",
                        "往期欠数",
                        "应缴金额",
                    ],
                )
                with fpdf.table(client_table):
                    pass
                fpdf.ln()

                # matters need attention
                fpdf.set_font(self.secondary_font_class_name, style="B")
                fpdf.cell(w=0, text="缴费方式及注意事项")
                fpdf.ln()
                fpdf.set_font(self.secondary_font_class_name)
                fpdf.cell(
                    w=0,
                    text="银行汇款：将上述款项汇入以下的银行账户，并注明姓名与单元编号。",
                )
                fpdf.ln()
                fpdf.set_font(self.secondary_font_class_name, style="B")
                fpdf.cell(w=0, text="户名：佛山金思远商业管理责任有限公司；")
                fpdf.ln()
                fpdf.cell(w=0, text="开户行：民生银行佛山分行顺德支行；")
                fpdf.ln()
                fpdf.cell(w=0, text="账号：677779777")
                fpdf.ln()

                fpdf.output(output_dir)
