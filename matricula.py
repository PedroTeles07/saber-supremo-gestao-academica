from abc import ABC
class Matricula:
    def __init__(self):
        self.__id = None
        self.__mesM = None
        self.__anoM = None
        self.__aluno = None
        self.__curso = None

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, codigo):
        if codigo <= 0:
            raise ValueError("Código inválido!")
        self.__id = codigo

    @property
    def mesM(self):
        return self.__mesM

    @mesM.setter
    def mesM(self, mes):
        if mes < 1 or mes > 12:
            raise ValueError("Mês inválido!")
        self.__mesM = mes

    @property
    def anoM(self):
        return self.__anoM

    @anoM.setter
    def anoM(self, ano):
        if ano < 1:
            raise ValueError("Ano inválido!")
        self.__anoM = ano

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

    def selecionar_aluno_e_curso(self, lista_alunos=None, lista_cursos=None):
        if lista_alunos:
            print("\n--- ALUNOS CADASTRADOS ---")
            for i, aluno in enumerate(lista_alunos, start=1):
                nome = getattr(aluno, "nome", str(aluno))
                codigo = getattr(aluno, "codigo", None)
                if codigo is not None:
                    print(f"{i} - {nome} (Código: {codigo})")
                else:
                    print(f"{i} - {nome}")

            while True:
                try:
                    escolha = int(input("Escolha o número do aluno: "))
                    if escolha < 1 or escolha > len(lista_alunos):
                        print("Aluno inválido!")
                        continue
                    self.aluno = lista_alunos[escolha - 1]
                    break
                except ValueError:
                    print("Digite um número válido!")
        else:
            while True:
                try:
                    identificacao = input("\nAluno (nome ou código): ")
                    if not identificacao or not identificacao.strip():
                        raise ValueError("Aluno inválido!")
                    self.aluno = identificacao.strip()
                    break
                except ValueError as erro:
                    print(erro)

        if lista_cursos:
            print("\n--- CURSOS CADASTRADOS ---")
            for i, curso in enumerate(lista_cursos, start=1):
                titulo = getattr(curso, "titulo", str(curso))
                valor = getattr(curso, "valor", None)
                if isinstance(valor, (int, float)):
                    print(f"{i} - {titulo} (R$ {valor:.2f})")
                else:
                    print(f"{i} - {titulo}")

            while True:
                try:
                    escolha = int(input("Escolha o número do curso: "))
                    if escolha < 1 or escolha > len(lista_cursos):
                        print("Curso inválido!")
                        continue
                    self.curso = lista_cursos[escolha - 1]
                    break
                except ValueError:
                    print("Digite um número válido!")
        else:
            while True:
                try:
                    nome_curso = input("\nTítulo/nome do curso: ")
                    if not nome_curso or not nome_curso.strip():
                        raise ValueError("Curso inválido!")
                    self.curso = nome_curso.strip()
                    break
                except ValueError as erro:
                    print(erro)

    def Matricular(self, lista_alunos=None, lista_cursos=None):
        while True:
            try:
                codigo = int(input("\nCódigo da matrícula: "))
                self.id = codigo
                break
            except ValueError as erro:
                print(erro)
                print("Digite um código válido!")

        while True:
            try:
                mes = int(input("\nMês da matrícula: "))
                self.mesM = mes
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                ano = int(input("\nAno da matrícula: "))
                self.anoM = ano
                break
            except ValueError as erro:
                print(erro)

        self.selecionar_aluno_e_curso(lista_alunos, lista_cursos)
        print("Matrícula realizada com sucesso!")

    def ExibirMatricula(self):
        print("\n--- DADOS DA MATRÍCULA ---")
        print(f"Código da matrícula: {self.id}")
        print(f"Mês da matrícula: {self.mesM}")
        print(f"Ano da matrícula: {self.anoM}")

        if hasattr(self.aluno, "nome"):
            print(f"Aluno: {self.aluno.nome}")
        else:
            print(f"Aluno: {self.aluno if self.aluno else 'Não informado'}")

        if hasattr(self.curso, "titulo"):
            print(f"Curso: {self.curso.titulo}")
        else:
            print(f"Curso: {self.curso if self.curso else 'Não informado'}")
