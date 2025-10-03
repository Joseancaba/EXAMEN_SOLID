
##Para probar ejercicio 1 corre python main.py
from biblioteca_examen import SistemaBiblioteca

class BusquedaBase: 
    def coincide(self, libro, valor):
        raise Exception("Método no implementado")
    
class BusquedaPorTitulo(BusquedaBase):
    def coincide(self, libro, valor):
        return valor.lower() in libro.titulo.lower()
    
class BusquedaPorAutor(BusquedaBase):
    def coincide(self, libro, valor):
        return valor.lower() in libro.autor.lower()
    
class BusquedaPorISBN(BusquedaBase):
    def coincide(self, libro, valor):
        return libro.isbn == valor
    
class BusquedaPorDisponibilidad(BusquedaBase):
    def coincide (self, libro, valor):
        esperado = str(valor).lower() == "true"
        return libro.disponible == esperado
    
class SistemaBiblioteca(SistemaBiblioteca):
    def __init__(self):
        super().__init__()
        self.estrategias = {
            "titulo": BusquedaPorTitulo(),
            "autor": BusquedaPorAutor(),
            "isbn": BusquedaPorISBN(),
            "disponible": BusquedaPorDisponibilidad()
        }

    def buscar_libro(self, criterio, valor):
        estrategia = self. estrategias.get(criterio)
        if estrategia is None:
            return []
        resultados = []
        for libro in self.libros:
            if estrategia.coincide(libro, valor):
                resultados.append(libro)
        return resultados