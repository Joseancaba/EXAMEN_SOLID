
#Para verificar que funcione corre python main_3.py
from biblioteca_examen import SistemaBiblioteca, Libro, Prestamo
from datetime import datetime
from ejercicio2 import ValidadorBiblioteca, ServicioNotificaciones

class IRepositorio:
    def guardar(self, libros, prestamos):
        raise Exception("Debes implementar 'guardar'")

    def cargar(self):
        return True

class RepositorioArchivo(IRepositorio):
    def __init__(self, ruta="biblioteca.txt"):
        self.ruta = ruta

    def guardar(self, libros, prestamos):
        try:
            with open(self.ruta, "w", encoding="utf-8") as f:
                f.write("Libros: " + str(len(libros)) + "\n")
                f.write("Préstamos: " + str(len(prestamos)) + "\n")
            return True
        except:
            return False

class SistemaBiblioteca(SistemaBiblioteca):
    def __init__(self, repositorio, validador=None, notificador=None):
        super().__init__()  
        self.repositorio = repositorio             
        self.validador = validador or ValidadorBiblioteca()
        self.notificador = notificador or ServicioNotificaciones()

    def agregar_libro(self, titulo, autor, isbn):
        error = self.validador.validar_libro(titulo, autor, isbn)
        if error:
            return error

        libro = Libro(self.contador_libro, titulo, autor, isbn, True)
        self.libros.append(libro)
        self.contador_libro += 1

        self.repositorio.guardar(self.libros, self.prestamos)
        return "Libro:" + titulo + " agregado correctamente"

    def realizar_prestamo(self, libro_id, usuario):
        error = self.validador.validar_usuario(usuario)
        if error:
            return error

        libro = None
        for l in self.libros:
            if l.id == libro_id:
                libro = l
                break

        if not libro:
            return "Error: Libro no encontrado"
        if not libro.disponible:
            return "Error: Libro no disponible"

        fecha = datetime.now().strftime("%Y-%m-%d")
        prestamo = Prestamo(self.contador_prestamo, libro_id, usuario, fecha)
        self.prestamos.append(prestamo)
        self.contador_prestamo += 1
        libro.disponible = False

        self.repositorio.guardar(self.libros, self.prestamos)
        self.notificador.enviar_prestamo(usuario, libro.titulo)
        return "Préstamo realizado a " + usuario

    def devolver_libro(self, prestamo_id):
        prestamo = None
        for p in self.prestamos:
            if p.id == prestamo_id:
                prestamo = p
                break

        if not prestamo:
            return "Error: Préstamo no encontrado"
        if prestamo.devuelto:
            return "Error: Libro ya devuelto"

        for libro in self.libros:
            if libro.id == prestamo.libro_id:
                libro.disponible = True
                break

        prestamo.devuelto = True
        self.repositorio.guardar(self.libros, self.prestamos)
        return "Libro devuelto exitosamente"
