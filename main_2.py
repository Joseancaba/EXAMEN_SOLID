# main_srp_demo.py
# Demo muy simple para probar SistemaBiblioteca

from ejercicio2 import SistemaBiblioteca

if __name__ == "__main__":
    s = SistemaBiblioteca()

    # Agregar libros
    print(s.agregar_libro("Cien Años de Soledad", "Gabriel García Márquez", "9780060883287"))
    print(s.agregar_libro("1984", "George Orwell", "9780451524935"))

    # Mostrar libros disponibles
    print("Libros disponibles:")
    for l in s.obtener_libros_disponibles():
        print("-", l.titulo)

    # Hacer un préstamo
    print(s.realizar_prestamo(1, "Juan Perez"))

    # Mostrar libros disponibles después del préstamo
    print("Libros disponibles después del préstamo:")
    for l in s.obtener_libros_disponibles():
        print("-", l.titulo)

    # Devolver el libro
    print(s.devolver_libro(1))
