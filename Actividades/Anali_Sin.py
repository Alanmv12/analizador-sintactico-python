class AnalizadorSintactico:
    def __init__(self, cadena):
        self.cadena = cadena.replace(" ", "")
        self.posicion = 0
        self.preanalisis = self.cadena[self.posicion] if self.cadena else None

    def coincidir(self, caracter_esperado):
        if self.preanalisis == caracter_esperado:
            self.posicion += 1
            if self.posicion < len(self.cadena):
                self.preanalisis = self.cadena[self.posicion]
            else:
                self.preanalisis = None
        else:
            raise Exception(f"Error de sintaxis: Se esperaba '{caracter_esperado}' pero se encontró '{self.preanalisis}'")

    def parse(self):
        if not self.cadena:
            return
        self.lista()
        if self.preanalisis is not None:
            raise Exception(f"Error: Caracteres inesperados al final: '{self.preanalisis}'")
        print(f"La cadena '{self.cadena}' es VALIDA.")

    def lista(self):
        self.digito()
        self.resto_lista()

    def resto_lista(self):
        if self.preanalisis == '+':
            self.coincidir('+')
            self.digito()
            self.resto_lista()
        elif self.preanalisis == '-':
            self.coincidir('-')
            self.digito()
            self.resto_lista()
        else:
            pass

    def digito(self):
        if self.preanalisis is not None and self.preanalisis.isdigit():
            self.coincidir(self.preanalisis)
        else:
            raise Exception(f"Error: Se esperaba un Dígito, se encontró '{self.preanalisis}'")

if __name__ == "__main__":
    pruebas = ["9+5-2", "1-0", "3", "9+5-", "+5", "9+A", "1 2"]
    for p in pruebas:
        try:
            parser = AnalizadorSintactico(p)
            parser.parse()
        except Exception as e:
            print(f"La cadena '{p.replace(' ', '')}' es INVALIDA. -> {e}")