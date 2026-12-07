from abc import ABC, abstractmethod
import re

class Validador(ABC):
    @abstractmethod
    def validar(self, valor:str):
        pass


class Usuario(Validador):
    def validar(self, valor:str)-> bool:
        ##estrutura de expressao regular
        ## Para validar o usuario, devo passar um valor que tenha letras de a-z minúsculas, 0-9 ou '_', de 5 a 20 caracteres
        regex = r"[a-z0-9_]{5,20}"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False

class Senha(Validador):
    def validar(self, valor: str) -> bool:
        regex = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@!#$%?]).{8,}$"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False

class Email(Validador):
    def validar(self, valor: str) -> bool:
        ## Pelo menos uma letra maiuscula, pelo menos uma minuscula, pelo menos um digito e pelo menos um simbolo especial, minimo de 8 caracteres
        regex = r"^[a-z0-9._%+-]+@[a-z0-9.-]+.\.[a-z0-9]{2,}$"
        if re.fullmatch(regex, valor):
            return True
        else:
            return False


def validar_dado(validador: Validador, valor:str):
    resultado = validador.validar(valor)
    print(f"Valor {valor} é válido? {'SIM' if resultado else 'NÃO'}")
