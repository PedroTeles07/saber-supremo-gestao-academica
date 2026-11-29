from datetime import date

class Matricula:
    def __init__(self) -> None:
        self.__id = None
        self.__mesMatricula = None
        self.__anoMatricula = None
        self.__aluno = None
        self.__curso = None

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, codigo) -> None:
        if codigo <= 0:
            raise ValueError("Código inválido!")
        self.__id = codigo

    @property
    def mesMatricula(self) -> int:
        return self.__mesMatricula

    @mesMatricula.setter
    def mesMatricula(self, mes) -> None:
        if mes < 1 or mes > 12:
            raise ValueError("Mês inválido!")
        self.__mesMatricula = mes

    @property
    def anoMatricula(self) -> int:
        return self.__anoMatricula

    @anoMatricula.setter
    def anoMatricula(self, ano) -> None:
        if ano < 1900 or ano > date.today().year:
            raise ValueError(f"Ano inválido! Digite de 1900 a {date.today().year}.")
        self.__anoMatricula = ano

    @property
    def aluno(self):
        return self.__aluno

    @aluno.setter
    def aluno(self, valor):
        if valor is None:
            raise ValueError("Aluno inválido!")
        self.__aluno = valor

    @property
    def curso(self):
        return self.__curso

    @curso.setter
    def curso(self, valor):
        if valor is None:
            raise ValueError("Curso inválido!")
        self.__curso = valor

    def _ler_numero(self, mensagem: str) -> int:
        while True:
            texto = input(mensagem).strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdigit():
                print("Digite apenas números!")
                continue

            return int(texto)

    def _escolher_da_lista(self, lista: list, mensagem: str):
        while True:
            escolha = self._ler_numero(mensagem)

            if escolha < 1 or escolha > len(lista):
                print("Opção inválida!")
                continue

            return lista[escolha - 1]

    def matricular(self, lista_alunos: list, lista_cursos: list) -> None:
        if not lista_alunos or not lista_cursos:
            raise ValueError("Cadastre ao menos um aluno e um curso antes de matricular!")

        while True:
            try:
                self.id = self._ler_numero("\nCódigo da matrícula: ")
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.mesMatricula = self._ler_numero("\nMês da matrícula: ")
                self.anoMatricula = self._ler_numero("Ano da matrícula: ")

                hoje = date.today()
                if (self.anoMatricula, self.mesMatricula) > (hoje.year, hoje.month):
                    raise ValueError("A matrícula não pode estar no futuro!")
                break
            except ValueError as erro:
                print(erro)

        print("\n--- ALUNOS CADASTRADOS ---")
        for i, aluno in enumerate(lista_alunos, start=1):
            print(f"{i} - {aluno.nome} (Código: {aluno.codigo})")
        self.aluno = self._escolher_da_lista(lista_alunos, "Escolha o número do aluno: ")

        print("\n--- CURSOS CADASTRADOS ---")
        for i, curso in enumerate(lista_cursos, start=1):
            print(f"{i} - {curso.titulo} (R$ {curso.valor:.2f})")
        self.curso = self._escolher_da_lista(lista_cursos, "Escolha o número do curso: ")

        print("\nMatrícula realizada com sucesso!")

    def exibirMatricula(self) -> None:
        print("\n--- DADOS DA MATRÍCULA ---")
        print(f"Código da matrícula: {self.id}")
        print(f"Data: {self.mesMatricula:02d}/{self.anoMatricula}")
        print(f"Aluno: {self.aluno.nome} (Código: {self.aluno.codigo})")
        print(f"Curso: {self.curso.titulo}")