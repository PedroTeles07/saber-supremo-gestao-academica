from funcionario_professor import Professor, Funcionario
from salario import Salario


class Coordenador(Professor):
    BONIFICACAO = 0.15

    def __init__(self, nome="", rg="", cpf="", nascimento=None, sexo="", matricula=None, setor="", cargo="", nivel=None,
                 formacao="", nivelProfessor="", disciplina="", area="") -> None:
        super().__init__(nome, rg, cpf, nascimento, sexo, matricula, setor,
                         cargo, nivel, formacao, nivelProfessor, disciplina)
        self.__area = area
        self.__plusSalario = 0.0

    @property
    def area(self) -> str:
        return self.__area

    @area.setter
    def area(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__area = valor

    @property
    def plusSalario(self) -> float:
        return self.__plusSalario

    def calcularPlusSalario(self) -> float:
        self.__plusSalario = round(self.calcularSalarioBase() * Coordenador.BONIFICACAO, 2)
        return self.__plusSalario

    def calcularSalarioBruto(self) -> float:
        return round(self.calcularSalarioBase() + self.calcularPlusSalario(), 2)

    def cadastrar(self) -> None:
        super().cadastrar()  
        while True:
            try:
                self.area = input("\nÁrea de coordenação: ").strip()
                break
            except ValueError as erro:
                print(erro)

        self.calcularPlusSalario()

    def exibir(self) -> None:
        super().exibir()
        print(f"Área de coordenação: {self.area}")
        print(f"Bonificação (15%): R$ {self.plusSalario:.2f}")

class CoordenadorAdm(Funcionario):
    BONIFICACAO = 0.135

    def __init__(self, nome="", rg="", cpf="", nascimento=None, sexo="",
                 matricula=None, setor="", cargo="", nivel=None,
                 area="") -> None:
        super().__init__(nome, rg, cpf, nascimento, sexo, matricula, setor,
                         cargo, nivel)
        self.__area = area
        self.__plusSalario = 0.0

    @property
    def area(self) -> str:
        return self.__area

    @area.setter
    def area(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__area = valor

    @property
    def plusSalario(self) -> float:
        return self.__plusSalario

    def calcularPlusSalario(self) -> float:
        self.__plusSalario = round(self.calcularSalarioBase() * CoordenadorAdm.BONIFICACAO, 2)
        return self.__plusSalario

    def calcularSalarioBruto(self) -> float:
        return round(self.calcularSalarioBase() + self.calcularPlusSalario(), 2)

    def cadastrar(self) -> None:
        super().cadastrar()  

        while True:
            try:
                self.area = input("\nÁrea de coordenação: ").strip()
                break
            except ValueError as erro:
                print(erro)

        self.calcularPlusSalario()

    def exibir(self) -> None:
        super().exibir()
        print(f"Área de coordenação: {self.area}")
        print(f"Bonificação (13,5%): R$ {self.plusSalario:.2f}")

if __name__ == "__main__":
    c = Coordenador()
    c.cadastrar()
    c.exibir()