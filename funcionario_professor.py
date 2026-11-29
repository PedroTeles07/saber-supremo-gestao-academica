from pessoa_aluno import Pessoa
from salario import Salario

class Funcionario(Pessoa):
    SALARIOS_TECNICO = {1: 1520.25, 2: 2362.67, 3: 2988.92, 4: 3572.77, 5: 4878.67}
    ALIQUOTA_INSS = 0.10

    def __init__(self, nome = "", rg = "", cpf = "", nascimento = None, sexo = "", matricula = None, setor = "", cargo = "", nivel = None) -> None:
        super().__init__(nome, rg, cpf, nascimento, sexo)
        self.__matricula = matricula
        self.__setor = setor
        self.__cargo = cargo
        self.__nivel = nivel

    @property
    def matricula(self) -> int:
        return self.__matricula

    @matricula.setter
    def matricula(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("Matrícula deve ser um número inteiro positivo!")
        self.__matricula = valor

    @property
    def setor(self) -> str:
        return self.__setor

    @setor.setter
    def setor(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__setor = valor

    @property
    def cargo(self) -> str:
        return self.__cargo

    @cargo.setter
    def cargo(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__cargo = valor

    @property
    def nivel(self) -> int:
        return self.__nivel

    @nivel.setter
    def nivel(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor not in (1, 2, 3, 4, 5):
            raise ValueError("O nível deve ser de 1 a 5 (A a E)!")
        self.__nivel = valor

    def _cadastrar_nivel(self) -> None:
        while True:
            letra = input("\nNível do técnico [A/B/C/D/E]: ").strip().upper()

            if letra == "":
                print("Campo obrigatório vazio!")
                continue

            if letra not in ("A", "B", "C", "D", "E"):
                print("Digite A, B, C, D ou E!")
                continue

            self.nivel = "ABCDE".index(letra) + 1
            break

    def _exibir_nivel(self) -> None:
        if self.nivel is not None:
            print(f"Nível: {'ABCDE'[self.nivel - 1]}")

    def calcularSalarioBase(self) -> float:
        if self.nivel is None:
            raise ValueError("Nível do técnico não informado!")
        return Funcionario.SALARIOS_TECNICO[self.nivel]

    def calcularSalarioBruto(self) -> float:
        return self.calcularSalarioBase()

    def gerarSalario(self) -> Salario:
        bruto = self.calcularSalarioBruto()
        inss = round(bruto * Funcionario.ALIQUOTA_INSS, 2)
        return Salario(bruto, inss)

    def exibirSalario(self) -> None:
        print("\n--- SALÁRIO ---")
        print(f"Salário base: R$ {self.calcularSalarioBase():.2f}")
        self.gerarSalario().exibirSalario()

    def cadastrar(self) -> None:
        super().cadastrar()  
        while True:
            texto = input("\nMatrícula: ").strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdecimal():
                print("Matrícula deve conter apenas números!")
                continue

            try:
                self.matricula = int(texto)
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.setor = input("\nSetor: ").strip()
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.cargo = input("\nCargo: ").strip()
                break
            except ValueError as erro:
                print(erro)

        self._cadastrar_nivel()

    def exibir(self) -> None:
        super().exibir()
        print(f"Matrícula: {self.matricula}")
        print(f"Setor: {self.setor}")
        print(f"Cargo: {self.cargo}")
        self._exibir_nivel()
        self.exibirSalario()

    

class Professor(Funcionario):
    SALARIOS_PROFESSOR = {"I": 4530.00, "II": 5325.50, "III": 8568.43}

    def __init__(self, nome = "", rg = "", cpf = "", nascimento = None, sexo = "", matricula = None, setor = "", cargo = "",
                 nivel = None, formacao = "", nivelProfessor = "", disciplina = "") -> None:
        super().__init__(nome, rg, cpf, nascimento, sexo, matricula, setor, cargo, nivel)
        self.__formacao = formacao
        self.__nivelProfessor = nivelProfessor
        self.__disciplina = disciplina

    @property
    def formacao(self) -> str:
        return self.__formacao

    @formacao.setter
    def formacao(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__formacao = valor

    @property
    def nivelProfessor(self) -> str:
        return self.__nivelProfessor

    @nivelProfessor.setter
    def nivelProfessor(self, valor: str) -> None:
        if valor not in ("I", "II", "III"):
            raise ValueError("O nível do professor deve ser I, II ou III!")
        self.__nivelProfessor = valor

    @property
    def disciplina(self) -> str:
        return self.__disciplina

    @disciplina.setter
    def disciplina(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        self.__disciplina = valor

    def _cadastrar_nivel(self) -> None:
        while True:
            try:
                self.nivelProfessor = input("\nNível do professor [I/II/III]: ").strip().upper()
                break
            except ValueError as erro:
                print(erro)

    def _exibir_nivel(self) -> None:
        print(f"Nível do professor: {self.nivelProfessor}")

    def calcularSalarioBase(self) -> float:
        if self.nivelProfessor not in Professor.SALARIOS_PROFESSOR:
            raise ValueError("Nível do professor não informado!")
        return Professor.SALARIOS_PROFESSOR[self.nivelProfessor]

    def cadastrar(self) -> None:
        super().cadastrar()  

        while True:
            try:
                self.formacao = input("\nFormação: ").strip()
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.disciplina = input("\nDisciplina: ").strip()
                break
            except ValueError as erro:
                print(erro)

    def exibir(self) -> None:
        super().exibir()
        print(f"Formação: {self.formacao}")
        print(f"Disciplina: {self.disciplina}")

if __name__ == "__main__":
    professor = Professor()
    professor.cadastrar()
    print("\nInformações do professor:")
    professor.exibir()