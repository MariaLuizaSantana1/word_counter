class ContadorDePalavras:
    def __init__(self, frase = str):
        self.__frase = frase

    @property
    def frase (self):
        return self.__frase
    
    @frase.setter
    def frase(self, frase):
        self.__frase = frase

    def contar(self):
        palavras = self.__frase.split()
        total_palavras = len(palavras)
        return total_palavras

    def __str__(self):
        return f"A frase digitada foi: {self.__frase}"

