import math
from funcionario_professor import Professor
from coordenador_adm import Coordenador


class Curso:
    VALOR_PADRAO = 865.23

    def __init__(self, titulo=None, descricao=None, valor=None, sala=None,
                 professor=None, coordenador=None) -> None:
        self.__titulo = None
        self.__descricao = None
        self.__valor = Curso.VALOR_PADRAO
        self.__sala = None
        self.__professor = None
        self.__coordenador = None

        if titulo is not None:
            self.titulo = titulo
        if descricao is not None:
            self.descricao = descricao
        if valor is not None:
            self.valor = valor
        if sala is not None:
            self.sala = sala
        if professor is not None:
            self.professor = professor
        if coordenador is not None:
            self.coordenador = coordenador

    @property
    def titulo(self) -> str:
        return self.__titulo

    @titulo.setter
    def titulo(self, valor_titulo: str) -> None:
        if not valor_titulo or not valor_titulo.strip():
            raise ValueError("Campo obrigatório não preenchido!")
        self.__titulo = valor_titulo.strip()

    @property
    def descricao(self) -> str:
        return self.__descricao

    @descricao.setter
    def descricao(self, valor_descricao: str) -> None:
        if not valor_descricao or not valor_descricao.strip():
            raise ValueError("Campo obrigatório não preenchido!")
        self.__descricao = valor_descricao.strip()

    @property
    def valor(self) -> float:
        return self.__valor

    @valor.setter
    def valor(self, novo_valor: float) -> None:
        if not isinstance(novo_valor, (int, float)) or isinstance(novo_valor, bool):
            raise ValueError("Valor inválido!")
        if not 0 < novo_valor < float("inf"):
            raise ValueError("Valor inválido!")
        self.__valor = novo_valor

    @property
    def sala(self) -> str:
        return self.__sala

    @sala.setter
    def sala(self, nova_sala: str) -> None:
        if not nova_sala or not nova_sala.strip():
            raise ValueError("Campo obrigatório não preenchido!")
        self.__sala = nova_sala.strip()

    @property
    def professor(self) -> Professor:
        return self.__professor

    @professor.setter
    def professor(self, valor: Professor) -> None:
        if not isinstance(valor, Professor):
            raise ValueError("Professor inválido!")
        self.__professor = valor

    @property
    def coordenador(self) -> Coordenador:
        return self.__coordenador

    @coordenador.setter
    def coordenador(self, valor: Coordenador) -> None:
        if not isinstance(valor, Coordenador):
            raise ValueError("Coordenador inválido!")
        self.__coordenador = valor

    def _escolher_da_lista(self, lista: list, mensagem: str):
        while True:
            texto = input(mensagem).strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdecimal():
                print("Digite apenas números!")
                continue

            escolha = int(texto)
            if escolha < 1 or escolha > len(lista):
                print("Opção inválida!")
                continue

            return lista[escolha - 1]

    def cadastrarCurso(self, lista_professores: list, lista_coordenadores: list) -> None:
        if not lista_professores or not lista_coordenadores:
            raise ValueError("Cadastre ao menos um professor e um coordenador antes de cadastrar o curso!")

        while True:
            try:
                self.titulo = input("\nTítulo do curso: ")
                print("Título cadastrado!")
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.descricao = input("\nDescrição do curso: ")
                print("Descrição cadastrada!")
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.sala = input("\nSala do curso: ")
                print("Sala cadastrada!")
                break
            except ValueError as erro:
                print(erro)

        print("\n--- PROFESSORES CADASTRADOS ---")
        for i, p in enumerate(lista_professores, start=1):
            print(f"{i} - {p.nome} (Nível {p.nivelProfessor})")
        self.professor = self._escolher_da_lista(lista_professores, "Escolha o número do professor: ")

        print("\n--- COORDENADORES CADASTRADOS ---")
        for i, c in enumerate(lista_coordenadores, start=1):
            print(f"{i} - {c.nome} (Área: {c.area})")
        self.coordenador = self._escolher_da_lista(lista_coordenadores, "Escolha o número do coordenador: ")

        print(f"\nValor do curso: R$ {self.valor:.2f}")
        print("Curso cadastrado com sucesso!")

    def calcularNumMinAluno(self) -> int:
        if self.professor is None:
            raise ValueError("O curso não possui professor cadastrado!")
        return math.ceil(self.professor.calcularSalarioBase() / self.valor)

    def exibirCurso(self) -> None:
        print("\n--- DADOS DO CURSO ---")
        print(f"Título: {self.titulo}")
        print(f"Descrição: {self.descricao}")
        print(f"Valor: R$ {self.valor:.2f}")
        print(f"Sala: {self.sala}")
        print(f"Professor: {self.professor.nome if self.professor else 'Não informado'}")
        print(f"Coordenador: {self.coordenador.nome if self.coordenador else 'Não informado'}")
        if self.professor:
            print(f"Mínimo de alunos para pagar o professor: {self.calcularNumMinAluno()}")

if __name__ == "__main__":
    prof = Professor(nome="Ana", nivelProfessor="III")
    curso = Curso("ADS", "Tecnologia", sala="Sala 101", professor=prof)
    print(curso.calcularNumMinAluno())