class Funcionario(Pessoa):
    def __init__(self, __matricula, __setor, __cargo, __nivel):
        self.__matricula = __matricula
        self.__setor = __setor
        self.__cargo = __cargo
        self.__nivel = __nivel

    def cadastrarFuncionario(self):
        self.__matricula = input("Digite a matrícula do funcionário: ")
        self.__setor = input("Digite o setor do funcionário: ")
        self.__cargo = input("Digite o cargo do funcionário: ")
        self.__nivel = input("Digite o nível do funcionário: ")

    def exibirFuncionario(self):
        print(f"Matrícula: {self.__matricula}")
        print(f"Setor: {self.__setor}")
        print(f"Cargo: {self.__cargo}")
        print(f"Nível: {self.__nivel}")



class Professor(Funcionario):
    def __init__(self, __matricula, __setor, __cargo, __nivel, __formacao, __disciplina):
        super().__init__(__matricula, __setor, __cargo, __nivel)
        self.__formacao = __formacao
        self.__nivelProfessor = __nivel
        self.__disciplina = __disciplina

    def cadastrarProfessor(self):
        super().cadastrarFuncionario()
        self.__formacao = input("Digite a formação do professor: ")
        self.__nivelProfessor = input("Digite o nível do professor: ")
        self.__disciplina = input("Digite a disciplina do professor: ")

    def exibirProfessor(self):
        super().exibirFuncionario()
        print(f"Formação: {self.__formacao}")
        print(f"Nível: {self.__nivelProfessor}")
        print(f"Disciplina: {self.__disciplina}")





class Funcionario(Pessoa):
    def __init__(self, __matricula, __setor, __cargo, __nivel):
        self.__matricula = __matricula
        self.__setor = __setor
        self.__cargo = __cargo
        self.nivel = __nivel

    @property
    def matricula(self):
        return self.__matricula

    @matricula.setter
    def matricula(self, valor):
        self.__matricula = valor

    @property
    def setor(self):
        return self.__setor

    @setor.setter
    def setor(self, valor):
        self.__setor = valor

    @property
    def cargo(self):
        return self.__cargo

    @cargo.setter
    def cargo(self, valor):
        self.__cargo = valor

    @property
    def nivel(self):
        return self.__nivel

    @nivel.setter
    def nivel(self, valor):
        if type(valor) is not int or valor not in (1, 2, 3, 4, 5):
            raise ValueError("O nível do funcionário deve ser de 1 a 5 (A a E).")
        self.__nivel = valor

    def cadastrarFuncionario(self):
        self.__matricula = input("Digite a matrícula do funcionário: ")
        self.__setor = input("Digite o setor do funcionário: ")
        self.__cargo = input("Digite o cargo do funcionário: ")
        self.nivel = int(input("Digite o nível do funcionário (1=A, 2=B, 3=C, 4=D, 5=E/CoordenadorADM, do menor ao maior salário): "))

    def exibirFuncionario(self):
        print(f"Matrícula: {self.__matricula}")
        print(f"Setor: {self.__setor}")
        print(f"Cargo: {self.__cargo}")
        print(f"Nível do funcionário: {'ABCDE'[self.nivel - 1]}")


class Professor(Funcionario):
    def __init__(self, __matricula, __setor, __cargo, __nivel, __formacao, __disciplina, __nivelProfessor):
        super().__init__(__matricula, __setor, __cargo, __nivel)
        self.__formacao = __formacao
        self.nivelProfessor = __nivelProfessor
        self.__disciplina = __disciplina

    @property
    def formacao(self):
        return self.__formacao

    @formacao.setter
    def formacao(self, valor):
        self.__formacao = valor

    @property
    def nivelProfessor(self):
        return self.__nivelProfessor

    @nivelProfessor.setter
    def nivelProfessor(self, valor):
        if type(valor) is not int or valor not in (1, 2, 3):
            raise ValueError("O nível do professor deve ser 1 (Mestre), 2 (Doutor) ou 3 (Pós-doutorado).")
        self.__nivelProfessor = valor

    @property
    def disciplina(self):
        return self.__disciplina

    @disciplina.setter
    def disciplina(self, valor):
        self.__disciplina = valor

    def cadastrarProfessor(self):
        super().cadastrarFuncionario()
        self.__formacao = input("Digite a formação do professor: ")
        self.nivelProfessor = int(input("Digite o nível do professor (1=Mestre, 2=Doutor, 3=Pós-doutorado): "))
        self.__disciplina = input("Digite a disciplina do professor: ")

    def exibirProfessor(self):
        super().exibirFuncionario()
        print(f"Formação: {self.__formacao}")
        titulacoes = ("Mestre", "Doutor", "Pós-doutorado")
        print(f"Nível do professor: {self.nivelProfessor} - {titulacoes[self.nivelProfessor - 1]}")
        print(f"Disciplina: {self.__disciplina}")
