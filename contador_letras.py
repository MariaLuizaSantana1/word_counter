class ContadorDeLetras:
    def __init__(self, palavra =str):
        self.__palavra =palavra

    @property
    def palavra(self):
        return self.__palavra
    
    @palavra.setter
    def palavra(self, palavra):
        self.__palavra = palavra

    def contar(self):
        total_letras = len(self.__palavra)
        return total_letras
    
    def __str__(self):
        return f"A palavra digitada foi: {self.__palavra}"


