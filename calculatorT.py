import math

class calculatorT:
    def __init__(self):

        self.angulo=0
        self.resultado=0

    def seno(self):

        self.resultado=math.sin(math.radians(self.angulo))
        return self.resultado
    
    def coseno (self):

        self.resultado= math.cos(math.radians(self.angulo))
        return self.resultado
    
    def tangente(self):

        self.resultado=math.tan(math.radians(self.angulo))
        return self.resultado