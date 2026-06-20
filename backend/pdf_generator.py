from fpdf import FPDF

import backend.utils as utils
from backend.utils import Fee, Client

from typing import List


class PDFGenerator:
    def __init__(self, primary_font="simfang.ttf", secondary_font="simhei.ttf"):
        self.primary_font_dir = utils.get_system_font(primary_font)
        self.secondary_font_dir = utils.get_system_font(secondary_font)

        self.__clients: List[Client] = []

        self.pdf = FPDF(orientation="P", unit="mm", format="A4")
        self.pdf.add_font(style="", fname=self.primary_font_dir)
        self.pdf.add_font(style="", fname=self.secondary_font_dir)

    def add_client(self, name, unit_number, fees):
        for client in self.__clients:
            if client.unit_number == unit_number:
                raise ValueError(
                    f"unit number '{unit_number}' is already assigned to another client"
                )
        self.__clients.append(Client(name, unit_number, fees))

    def del_client(self, unit_number, suppress=False):
        client = next(
            (client for client in self.__clients if client.unit_number == unit_number),
            None,
        )
        if client:
            self.__clients.remove(client)
            return True
        elif not suppress:
            raise KeyError(f"{unit_number} does not exist")
        else:
            return False

    def get_client(self, unit_number):
        return next(
            (client for client in self.__clients if client.unit_number == unit_number),
            None,
        )

    def has_client(self, unit_number):
        return any(client.unit_number == unit_number for client in self.__clients)

    def output(self, name, **kwargs):
        self.pdf.output(name=name, **kwargs)
