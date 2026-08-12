class calculator:
    def __init__(self):

        self.num_1=0
        self.num_2=0
        self.resultado=0

        pass

    def suma(self):

        self.resultado= self.num_1+self.num_2
        return self.resultado
    
    def resta (self):

        self.resultado= self.num_1-self.num_2
        return self.resultado
    
    def multiplicacion(self):

        self.resultado=self.num_1*self.num_2
        return self.resultado
    
    def divicion(self):

        if self.num_2 == 0:
            return print("Error. Inconsistencia matematica")
        else:
            self.resultado=self.num_1/self.num_2
        return self.resultado

    def potenciacion(self):
        
        self.resultado=self.num_1**self.num_2
        return self.resultado

    def mcd(self):
        a=self.num_1
        b=self.num_2
        while b != 0:
            a, b = b, a % b
        self.resultado=a
        return self.resultado

    def mcm(self):
        a=self.num_1
        b=self.num_2
        if a == 0 or b == 0:
            return print("Error. Inconsistencia matematica")
        else:
            self.resultado=abs(a*b)//self.mcd()
        return self.resultado
    
    def raiz(self):

        if self.num_1 < 0:
            return print("Error. Inconsistencia matematica")
        else:
            self.resultado=self.num_1**(1/self.num_2)
        return self.resultado
