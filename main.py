from abc import ABC, abstractmethod
from datetime import date
from math import ceil, isfinite

class Pessoa(ABC):
    def __init__(self, nome = "", rg = "", cpf = "", nascimento = None, sexo = "") -> None:
        self.__nome = nome
        self.__rg = rg
        self.__cpf = cpf
        self.__nascimento = nascimento
        self.__sexo = sexo 

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self,valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("Campo obrigatorio vazio!")
        else:
            self.__nome = valor

    @property
    def rg(self) -> str:
        return self.__rg

    @rg.setter
    def rg(self, valor: str) -> None:
        if valor.strip() == "" or len(valor) != 8 or not valor.isdecimal():
            raise ValueError("Campo obrigatorio vazio ou incorreto!")
        else:
            self.__rg = valor

    @property
    def cpf(self) -> str:
        return self.__cpf

    @cpf.setter
    def cpf(self, valor: str) -> None:
        if valor.strip() == "" or len(valor) != 11 or not valor.isdecimal():
            raise ValueError("Campo obrigatorio vazio ou incorreto!")
        else:
            self.__cpf = valor

    @property
    def nascimento(self) -> date:
        return self.__nascimento

    @nascimento.setter
    def nascimento(self, valor: date) -> None:
        self.validar_nascimento(valor)
        self.__nascimento = valor

    @property
    def sexo(self) -> str:
        return self.__sexo

    @sexo.setter
    def sexo(self, valor: str) -> None:
        if valor.strip() == "" or (valor != "M" and valor != "F"):
            raise ValueError("Campo obrigatorio vazio ou incorreto!")
        else:
            self.__sexo = valor

    def validar_nascimento(self,nascimento: date, idade_minima=18) -> None:
        hoje = date.today()

        if nascimento > hoje:
            raise ValueError("A data não pode estar no futuro!")

        if nascimento.year < 1900:
            raise ValueError("Ano de nascimento inválido!")

        idade = hoje.year - nascimento.year
        if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
            idade -= 1

        if idade < idade_minima:
            raise ValueError(f"Usuario deve ter pelo menos {idade_minima} anos!")
        
    @abstractmethod
    def Cadastrar(self) -> None:
        while True:
            try:
                self.nome = input("\nNome: ").strip()
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.rg = input("\nRg[8 digitos]: ").strip()
                break
            except ValueError as erro:
                print(erro)

        while True:
            try:
                self.cpf = input("\nCpf[11 digitos]: ").strip()
                break
            except ValueError as erro:
                print(erro)

        while True:
            ano = input("\nAno nascimento: ").strip()
            mes = input("Mês nascimento: ").strip()
            dia = input("Dia nascimento: ").strip()

            if ano == "" or mes == "" or dia == "":
                print("Campo obrigatório vazio!")
                continue

            try:
                nascimento = date(int(ano), int(mes), int(dia))
            
            except ValueError:
                print("Data inválida! Digite apenas números e uma data que exista.")
                continue

            try:
                self.nascimento = nascimento
                break
            except ValueError as erro:
                print(erro)
                continue

        while True:
            try:
                self.sexo = input("\nSexo[M/F]: ").strip().upper()
                break
            except ValueError as erro:
                print(erro)     
        

    @abstractmethod
    def Exibir(self) -> None:
        print(f"\nNome: {self.nome}")
        print(f"RG: {self.rg}")
        print(f"CPF: {self.cpf}")
        print(f"Nascimento: {self.nascimento.strftime('%d/%m/%Y')}")
        print(f"Sexo: {self.sexo}")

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

class Aluno(Pessoa):
    def __init__(self, nome = "", rg = "", cpf = "", nascimento = None, sexo = "", codigo = None, interesse = False, desconto = 0.0) -> None:
        super().__init__(nome, rg, cpf, nascimento, sexo)
        self.__codigo = codigo
        self.__interesse = interesse
        self.__desconto = desconto

    @property
    def codigo(self) -> int:
        return self.__codigo

    @codigo.setter
    def codigo(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("Código deve ser um número inteiro positivo!")
        self.__codigo = valor

    @property
    def interesse(self) -> bool:
        return self.__interesse

    @interesse.setter
    def interesse(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("Campo obrigatorio vazio ou incorreto!")
        else:
            self.__interesse = valor

    @property
    def desconto(self) -> float:
        return self.__desconto

    @desconto.setter
    def desconto(self, valor: float) -> None:
        if not 0 <= valor <= 100:
            raise ValueError("O desconto deve ser um valor entre 0 e 100!")
        else:
            self.__desconto = valor

    def cadastrarAluno(self) -> None:
        super().Cadastrar()

        while True:
            texto = input("\nCódigo: ").strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdecimal():
                print("Código deve conter apenas números!")
                continue

            try:
                self.codigo = int(texto)
                break
            except ValueError as erro:
                print(erro)
        while True:
            resposta = input("\nPossui interesse em algum curso? [S/N]: ").strip().upper()
            if resposta in ("S", "N"):
                self.interesse = (resposta == "S")
                break
            print("Digite S ou N!")

        while True:
            texto = input("\nDesconto [0 se não tiver]: ").strip().replace(",", ".")
            try:
                valor = float(texto)
            except ValueError:
                print("Digite um número válido!")
                continue 

            try:
                self.desconto = valor
                break
            except ValueError as erro:
                print(erro)
                continue
    def exibirAluno(self) -> None:
        super().Exibir()
        print(f"Código: {self.codigo}")
        print(f"Possui interesse em cursos: {'Sim' if self.interesse else 'Não'}")
        print(f"Desconto: {self.desconto}%")

    def Cadastrar(self) -> None:
        self.cadastrarAluno()

    def Exibir(self) -> None:
        self.exibirAluno()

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

    def cadastrarFuncionario(self) -> None:
        super().Cadastrar()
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

    def exibirFuncionario(self) -> None:
        super().Exibir()
        print(f"Matrícula: {self.matricula}")
        print(f"Setor: {self.setor}")
        print(f"Cargo: {self.cargo}")
        self._exibir_nivel()
        self.exibirSalario()

    def Cadastrar(self) -> None:
        self.cadastrarFuncionario()

    def Exibir(self) -> None:
        self.exibirFuncionario()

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

    def cadastrarProfessor(self) -> None:
        super().Cadastrar()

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

    def exibirProfessor(self) -> None:
        super().Exibir()
        print(f"Formação: {self.formacao}")
        print(f"Disciplina: {self.disciplina}")

    def Cadastrar(self) -> None:
        self.cadastrarProfessor()

    def Exibir(self) -> None:
        self.exibirProfessor()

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

    def cadastrarCoordenadorProf(self) -> None:
        super().Cadastrar()
        while True:
            try:
                self.area = input("\nÁrea de coordenação: ").strip()
                break
            except ValueError as erro:
                print(erro)

        self.calcularPlusSalario()

    def exibirCoordenadorProf(self) -> None:
        super().Exibir()
        print(f"Área de coordenação: {self.area}")
        print(f"Bonificação (15%): R$ {self.plusSalario:.2f}")

    def Cadastrar(self) -> None:
        self.cadastrarCoordenadorProf()

    def Exibir(self) -> None:
        self.exibirCoordenadorProf()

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

    def cadastrarCoordenadorAdm(self) -> None:
        super().Cadastrar()

        while True:
            try:
                self.area = input("\nÁrea de coordenação: ").strip()
                break
            except ValueError as erro:
                print(erro)

        self.calcularPlusSalario()

    def exibirCoordenadorAdm(self) -> None:
        super().Exibir()
        print(f"Área de coordenação: {self.area}")
        print(f"Bonificação (13,5%): R$ {self.plusSalario:.2f}")

    def Cadastrar(self) -> None:
        self.cadastrarCoordenadorAdm()

    def Exibir(self) -> None:
        self.exibirCoordenadorAdm()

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

    def calcularNumMinAluno(self) -> int:
        if self.professor is None:
            raise ValueError("O curso não possui professor cadastrado!")
        return ceil(self.professor.calcularSalarioBase() / self.valor)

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
    def id(self, codigo: int) -> None:
        if codigo <= 0:
            raise ValueError("Código inválido!")
        self.__id = codigo

    @property
    def mesMatricula(self) -> int:
        return self.__mesMatricula

    @mesMatricula.setter
    def mesMatricula(self, mes: int) -> None:
        if mes < 1 or mes > 12:
            raise ValueError("Mês inválido!")
        self.__mesMatricula = mes

    @property
    def anoMatricula(self) -> int:
        return self.__anoMatricula

    @anoMatricula.setter
    def anoMatricula(self, ano: int) -> None:
        if ano < 1900 or ano > date.today().year:
            raise ValueError(f"Ano inválido! Digite de 1900 a {date.today().year}.")
        self.__anoMatricula = ano

    @property
    def aluno(self) -> Aluno:
        return self.__aluno

    @aluno.setter
    def aluno(self, valor: Aluno) -> None:
        if valor is None:
            raise ValueError("Aluno inválido!")
        self.__aluno = valor

    @property
    def curso(self) -> Curso:
        return self.__curso

    @curso.setter
    def curso(self, valor: Curso) -> None:
        if valor is None:
            raise ValueError("Curso inválido!")
        self.__curso = valor

    def _ler_numero(self, mensagem: str) -> int:
        while True:
            texto = input(mensagem).strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdecimal():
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


    def exibirMatricula(self) -> None:
        print("\n--- DADOS DA MATRÍCULA ---")
        print(f"Código da matrícula: {self.id}")
        print(f"Data: {self.mesMatricula:02d}/{self.anoMatricula}")
        print(f"Aluno: {self.aluno.nome} (Código: {self.aluno.codigo})")
        print(f"Curso: {self.curso.titulo}")

class Menu:
    def __init__(self) -> None:
        self.__alunos = []
        self.__tecnicos = []
        self.__professores = []
        self.__coordenadores = []
        self.__coordenadoresAdm = []
        self.__cursos = []
        self.__matriculas = []
        self._carregar_dados_iniciais()

    def _criar_matricula(self, codigo: int, mes: int, ano: int, aluno: Aluno, curso: Curso) -> Matricula:
        matricula = Matricula()
        matricula.id = codigo
        matricula.mesMatricula = mes
        matricula.anoMatricula = ano
        matricula.aluno = aluno
        matricula.curso = curso
        return matricula

    def _carregar_dados_iniciais(self) -> None:
        prof1 = Professor(nome="Carlos Almeida", rg="12345678", cpf="11122233344",
                          nascimento=date(1980, 5, 10), sexo="M", matricula=1001,
                          setor="Educação", cargo="Professor",
                          formacao="Mestrado em Computação", nivelProfessor="I",
                          disciplina="Programação")
        prof2 = Professor(nome="Juliana Martins", rg="23456789", cpf="22233344455",
                          nascimento=date(1985, 8, 22), sexo="F", matricula=1002,
                          setor="Educação", cargo="Professor",
                          formacao="Doutorado em Redes", nivelProfessor="II",
                          disciplina="Redes de Computadores")
        prof3 = Professor(nome="Mariana Souza", rg="34567890", cpf="33344455566",
                          nascimento=date(1978, 2, 14), sexo="F", matricula=1003,
                          setor="Educação", cargo="Professor",
                          formacao="Doutorado em Banco de Dados", nivelProfessor="III",
                          disciplina="Banco de Dados")

        coord1 = Coordenador(nome="Ricardo Lima", rg="45678901", cpf="44455566677",
                             nascimento=date(1975, 11, 3), sexo="M", matricula=2001,
                             setor="Coordenação", cargo="Coordenador de Curso",
                             formacao="Doutorado em Engenharia de Software",
                             nivelProfessor="III", disciplina="Engenharia de Software",
                             area="Tecnologia da Informação")
        coord2 = Coordenador(nome="Fernanda Costa", rg="56789012", cpf="55566677788",
                             nascimento=date(1982, 6, 30), sexo="F", matricula=2002,
                             setor="Coordenação", cargo="Coordenadora de Curso",
                             formacao="Mestrado em Segurança da Informação",
                             nivelProfessor="II", disciplina="Segurança da Informação",
                             area="Segurança e Redes")
        coord1.calcularPlusSalario()
        coord2.calcularPlusSalario()

        coordAdm = CoordenadorAdm(nome="Paulo Nunes", rg="67890123", cpf="66677788899",
                                  nascimento=date(1979, 9, 17), sexo="M", matricula=3001,
                                  setor="Secretaria", cargo="Coordenador Administrativo",
                                  nivel=4, area="Secretaria Acadêmica")
        coordAdm.calcularPlusSalario()

        tec1 = Funcionario(nome="Luciana Rocha", rg="78901234", cpf="77788899900",
                           nascimento=date(1990, 4, 18), sexo="F", matricula=4001,
                           setor="Atendimento", cargo="Técnico Administrativo", nivel=2)
        tec2 = Funcionario(nome="Bruno Teixeira", rg="89012345", cpf="88899900011",
                           nascimento=date(1993, 1, 7), sexo="M", matricula=4002,
                           setor="Administrativo", cargo="Técnico Administrativo", nivel=1)

        aluno1 = Aluno(nome="Ana Beatriz", rg="90123456", cpf="99900011122",
                       nascimento=date(2002, 3, 12), sexo="F", codigo=101,
                       interesse=True, desconto=10.0)
        aluno2 = Aluno(nome="Pedro Henrique", rg="01234567", cpf="00011122233",
                       nascimento=date(2001, 7, 25), sexo="M", codigo=102,
                       interesse=True, desconto=0.0)
        aluno3 = Aluno(nome="Camila Santos", rg="11223344", cpf="12312312312",
                       nascimento=date(2003, 1, 9), sexo="F", codigo=103,
                       interesse=False, desconto=15.5)
        aluno4 = Aluno(nome="Lucas Ferreira", rg="22334455", cpf="32132132132",
                       nascimento=date(2000, 10, 30), sexo="M", codigo=104,
                       interesse=True, desconto=5.0)

        curso1 = Curso(titulo="Análise e Desenvolvimento de Sistemas",
                       descricao="Curso superior de tecnologia", sala="Sala 101",
                       professor=prof3, coordenador=coord1)
        curso2 = Curso(titulo="Redes de Computadores",
                       descricao="Infraestrutura e redes", sala="Sala 201",
                       professor=prof2, coordenador=coord2)
        curso3 = Curso(titulo="Segurança da Informação",
                       descricao="Proteção de sistemas e dados", sala="Sala 202",
                       professor=prof1, coordenador=coord2)

        self.__professores.extend([prof1, prof2, prof3])
        self.__coordenadores.extend([coord1, coord2])
        self.__coordenadoresAdm.append(coordAdm)
        self.__tecnicos.extend([tec1, tec2])
        self.__alunos.extend([aluno1, aluno2, aluno3, aluno4])
        self.__cursos.extend([curso1, curso2, curso3])
        self.__matriculas.append(self._criar_matricula(1, 2, 2026, aluno1, curso1))
        self.__matriculas.append(self._criar_matricula(2, 3, 2026, aluno2, curso1))
        self.__matriculas.append(self._criar_matricula(3, 3, 2026, aluno3, curso2))

    def _ler_opcao(self, minimo: int, maximo: int) -> int:
        while True:
            texto = input("\nOpção: ").strip()

            if texto == "":
                print("Campo obrigatório vazio!")
                continue

            if not texto.isdecimal():
                print("Digite apenas números!")
                continue

            opcao = int(texto)
            if opcao < minimo or opcao > maximo:
                print(f"Digite uma opção de {minimo} a {maximo}!")
                continue

            return opcao

    def _matricula_existe(self, matricula: int) -> bool:
        todos = (self.__tecnicos + self.__professores
                 + self.__coordenadores + self.__coordenadoresAdm)
        for funcionario in todos:
            if funcionario.matricula == matricula:
                return True
        return False

    def _exibir_pessoas(self, lista: list, mensagem_vazia: str) -> None:
        if len(lista) == 0:
            print(f"\n{mensagem_vazia}")
            return

        for pessoa in lista:
            pessoa.Exibir()
            print("-" * 40)

    def _cadastrar_aluno(self) -> None:
        aluno = Aluno()
        aluno.Cadastrar()

        for a in self.__alunos:
            if a.codigo == aluno.codigo:
                print("\nJá existe um aluno com esse código! Cadastro cancelado.")
                return

        self.__alunos.append(aluno)
        print("\nAluno cadastrado com sucesso!")

    def _cadastrar_funcionario(self, funcionario: Funcionario, lista: list) -> None:
        funcionario.Cadastrar()

        if self._matricula_existe(funcionario.matricula):
            print("\nJá existe um funcionário com essa matrícula! Cadastro cancelado.")
            return

        lista.append(funcionario)
        print("\nFuncionário cadastrado com sucesso!")

    def _cadastrar_curso(self) -> None:
        curso = Curso()

        try:
            curso.cadastrarCurso(self.__professores, self.__coordenadores)
        except ValueError as erro:
            print(f"\n{erro}")
            return

        self.__cursos.append(curso)
        print("\nCurso cadastrado com sucesso!")

    def _exibir_cursos(self) -> None:
        if len(self.__cursos) == 0:
            print("\nNenhum curso cadastrado!")
            return

        for curso in self.__cursos:
            curso.exibirCurso()
            print("-" * 40)

    def _mostrar_minimo_alunos(self) -> None:
        if len(self.__cursos) == 0:
            print("\nNenhum curso cadastrado!")
            return

        print("\n--- CURSOS CADASTRADOS ---")
        for i, curso in enumerate(self.__cursos, start=1):
            print(f"{i} - {curso.titulo}")

        escolha = self._ler_opcao(1, len(self.__cursos))
        curso = self.__cursos[escolha - 1]

        print(f"\nValor por aluno: R$ {curso.valor:.2f}")
        print(f"Salário do professor: R$ {curso.professor.calcularSalarioBase():.2f}")
        print(f"Mínimo de alunos para pagar o professor: {curso.calcularNumMinAluno()}")

    def _matricular(self) -> None:
        matricula = Matricula()

        try:
            matricula.matricular(self.__alunos, self.__cursos)
        except ValueError as erro:
            print(f"\n{erro}")
            return

        for m in self.__matriculas:
            if m.id == matricula.id:
                print("\nJá existe uma matrícula com esse código! Matrícula cancelada.")
                return
            if m.aluno is matricula.aluno and m.curso is matricula.curso:
                print("\nAluno já matriculado neste curso! Matrícula cancelada.")
                return

        self.__matriculas.append(matricula)
        print("\nMatrícula realizada com sucesso!")

    def _exibir_matriculas(self) -> None:
        if len(self.__matriculas) == 0:
            print("\nNenhuma matrícula cadastrada!")
            return

        for matricula in self.__matriculas:
            matricula.exibirMatricula()
            print("-" * 40)

    def executar(self) -> None:
        while True:
            print("\n===== FACULDADE SABER SUPREMO =====")
            print("1 - Cadastrar aluno")
            print("2 - Exibir alunos")
            print("3 - Cadastrar técnico administrativo")
            print("4 - Exibir técnicos administrativos")
            print("5 - Cadastrar professor")
            print("6 - Exibir professores")
            print("7 - Cadastrar coordenador de curso")
            print("8 - Exibir coordenadores de curso")
            print("9 - Cadastrar coordenador administrativo")
            print("10 - Exibir coordenadores administrativos")
            print("11 - Cadastrar curso")
            print("12 - Exibir cursos")
            print("13 - Número mínimo de alunos de um curso")
            print("14 - Matricular aluno")
            print("15 - Exibir matrículas")
            print("0 - Sair")

            opcao = self._ler_opcao(0, 15)

            if opcao == 1:
                self._cadastrar_aluno()
            elif opcao == 2:
                self._exibir_pessoas(self.__alunos, "Nenhum aluno cadastrado!")
            elif opcao == 3:
                self._cadastrar_funcionario(Funcionario(), self.__tecnicos)
            elif opcao == 4:
                self._exibir_pessoas(self.__tecnicos, "Nenhum técnico administrativo cadastrado!")
            elif opcao == 5:
                self._cadastrar_funcionario(Professor(), self.__professores)
            elif opcao == 6:
                self._exibir_pessoas(self.__professores, "Nenhum professor cadastrado!")
            elif opcao == 7:
                self._cadastrar_funcionario(Coordenador(), self.__coordenadores)
            elif opcao == 8:
                self._exibir_pessoas(self.__coordenadores, "Nenhum coordenador cadastrado!")
            elif opcao == 9:
                self._cadastrar_funcionario(CoordenadorAdm(), self.__coordenadoresAdm)
            elif opcao == 10:
                self._exibir_pessoas(self.__coordenadoresAdm, "Nenhum coordenador administrativo cadastrado!")
            elif opcao == 11:
                self._cadastrar_curso()
            elif opcao == 12:
                self._exibir_cursos()
            elif opcao == 13:
                self._mostrar_minimo_alunos()
            elif opcao == 14:
                self._matricular()
            elif opcao == 15:
                self._exibir_matriculas()
            else:
                print("\nEncerrando o sistema...")
                break

if __name__ == "__main__":
    Menu().executar()
