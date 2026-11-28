from math import isfinite


class Salario:
    def __init__(
        self, salarioBruto: float, inss: float, outrasDeducoesLegais: float = 0.0
    ) -> None:
        self.salarioBruto = salarioBruto
        self.inss = inss
        self.outrasDeducoesLegais = outrasDeducoesLegais

    @staticmethod
    def _validar_valor(valor: float) -> None:
        if not isfinite(valor) or valor < 0:
            raise ValueError("Informe um valor monetário finito e não negativo.")

    @property
    def salarioBruto(self) -> float:
        return self._salarioBruto

    @salarioBruto.setter
    def salarioBruto(self, valor: float) -> None:
        self._validar_valor(valor)
        self._salarioBruto = valor

    @property
    def inss(self) -> float:
        return self._inss

    @inss.setter
    def inss(self, valor: float) -> None:
        self._validar_valor(valor)
        self._inss = valor

    @property
    def outrasDeducoesLegais(self) -> float:
        return self._outrasDeducoesLegais

    @outrasDeducoesLegais.setter
    def outrasDeducoesLegais(self, valor: float) -> None:
        self._validar_valor(valor)
        self._outrasDeducoesLegais = valor

    @property
    def irrf(self) -> float:
        return self.calcularIrrf()

    @property
    def planoSaude(self) -> float:
        return 175.00

    @property
    def salarioLiquido(self) -> float:
        return self.calcularSalario()

    def calcularSalario(self) -> float:
        return round(self.salarioBruto - self.inss - self.irrf - self.planoSaude, 2)

    def calcularIrrf(self) -> float:
        """Calcula o IRRF mensal pela tabela de 2026."""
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
