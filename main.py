# main.py
from ejercicio1 import SistemaBiblioteca, BusquedaBase

def ver_libros(lista):
    for l in lista:
        estado = "Disponible" if l.disponible else "Prestado"
        print(f"- (id {l.id}) {l.titulo} | {l.autor} | {estado}")

if __name__ == "__main__":
    s = SistemaBiblioteca()

    print("AGREGANDO LIBROS")
    print(s.agregar_libro("Cien Años de Soledad", "Gabriel Garcia Marquez", "9780060883287"))
    print(s.agregar_libro("El Principito", "Antoine de Saint-Exupéry", "9780156012195"))
    print(s.agregar_libro("1984", "George Orwell", "9780451524935"))

    print("\nBUSCAR POR AUTOR: 'garcia' ")
    res = s.buscar_libro("autor", "garcia")
    ver_libros(res)

    print("\nHACER PRÉSTAMO DEL ID 1")
    print(s.realizar_prestamo(1, "Juan Perez"))

    print("\nBUSCAR DISPONIBLES")
    res = s.buscar_libro("disponible", "true")
    ver_libros(res)

    class BusquedaPorTituloExacto(BusquedaBase):
        def coincide(self, libro, valor):
            return libro.titulo == valor

    s.estrategias["titulo_exacto"] = BusquedaPorTituloExacto()

    print("\nBUSCAR POR TITULO EXACTO: '1984")
    res = s.buscar_libro("titulo_exacto", "1984")
    ver_libros(res)
