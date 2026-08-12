
class calculadoraE:
    def __init__(self):

        self.valor=0
        self.resultado=0
        pass

    def factorial (self):

        if self.valor < 0:
            return print("Error. Inconsistencia matematica")
        elif self.valor == 0:
            self.resultado=1
        else:
            self.resultado=1
            for i in range(1, self.valor + 1):
                self.resultado *= i
        return self.resultado

    def fibonacci(self):

        if self.valor < 0:
            return print("Error. Inconsistencia matematica")
        elif self.valor == 0:
            self.resultado=0
        elif self.valor == 1:
            self.resultado=1
        else:
            a=0
            b=1
            for i in range(2, self.valor + 1):
                temp = a
                a=b
                b=a+b
            self.resultado=b
        return self.resultado

    def IVA (self):

        self.resultado=self.valor*0.19
        return self.resultado