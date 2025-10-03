
from ejercicio3 import SistemaBiblioteca, RepositorioArchivo

if __name__ == "__main__":
    repo = RepositorioArchivo("biblioteca.txt")
    s = SistemaBiblioteca(repo)

    print(s.agregar_libro("Cien Años de Soledad", "Gabriel García Márquez", "9780060883287"))
    print(s.agregar_libro("1984", "George Orwell", "9780451524935"))

    print("Libros disponibles:")
    for l in s.obtener_libros_disponibles():
        print("-", l.titulo)

    print(s.realizar_prestamo(1, "Juan Perez"))

    print("Libros disponibles después del préstamo:")
    for l in s.obtener_libros_disponibles():
        print("-", l.titulo)

    print(s.devolver_libro(1))
