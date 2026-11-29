from math import isfinite

class Salario:
    PLANO_SAUDE = 175.00

    def __init__(self, salarioBruto, inss, outrasDeducoesLegais=0.0) -> None:
        self.salarioBruto = salarioBruto
        self.inss = inss
        self.outrasDeducoesLegais = outrasDeducoesLegais

    @staticmethod
    def _validar_valor(valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise ValueError("Informe um valor numérico!")
        if not isfinite(valor) or valor < 0:
            raise ValueError("Informe um valor finito e não negativo!")

    @property
    def salarioBruto(self) -> float:
        return self.__salarioBruto

    @salarioBruto.setter
    def salarioBruto(self, valor: float) -> None:
        self._validar_valor(valor)
        if valor == 0:
            raise ValueError("O salário bruto deve ser maior que zero!")
        self.__salarioBruto = valor

    @property
    def inss(self) -> float:
        return self.__inss

    @inss.setter
    def inss(self, valor: float) -> None:
        self._validar_valor(valor)
        self.__inss = valor

    @property
    def outrasDeducoesLegais(self) -> float:
        return self.__outrasDeducoesLegais

    @outrasDeducoesLegais.setter
    def outrasDeducoesLegais(self, valor: float) -> None:
        self._validar_valor(valor)
        self.__outrasDeducoesLegais = valor

    @property
    def irrf(self) -> float:
        return self._calcularIrrf()

    @property
    def planoSaude(self) -> float:
        return Salario.PLANO_SAUDE

    @property
    def salarioLiquido(self) -> float:
        return self.calcularSalario()

    def calcularSalario(self) -> float:
        return round(self.salarioBruto - self.inss - self.irrf - self.planoSaude, 2)

    def _calcularIrrf(self) -> float:
        bruto = self.salarioBruto
        deducoes_legais = self.inss + self.outrasDeducoesLegais
        base = round(max(0.0, bruto - max(deducoes_legais, 607.20)), 2)

        if base <= 2428.80:
            imposto = 0.0
        elif base <= 2826.65:
            imposto = base * 0.075 - 182.16
        elif base <= 3751.05:
            imposto = base * 0.15 - 394.16
        elif base <= 4664.68:
            imposto = base * 0.225 - 675.49
        else:
            imposto = base * 0.275 - 908.73

        reducao = 0.0
        if bruto <= 5000.00:
            reducao = 312.89
        elif bruto <= 7350.00:
            reducao = max(0.0, 978.62 - 0.133145 * bruto)

        return round(max(0.0, imposto - reducao), 2)

    def exibirSalario(self) -> None:
        print(f"Salário bruto: R$ {self.salarioBruto:.2f}")
        print(f"INSS: R$ {self.inss:.2f}")
        print(f"IRRF: R$ {self.irrf:.2f}")
        print(f"Plano de saúde: R$ {self.planoSaude:.2f}")
        print(f"Salário líquido: R$ {self.salarioLiquido:.2f}")

if __name__ == "__main__":
    salario = Salario(salarioBruto=6000.00, inss=600.00, outrasDeducoesLegais=100.00)
    salario.exibirSalario()