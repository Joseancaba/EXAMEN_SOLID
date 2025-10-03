
# Para verificar la funcionalidad corremos python main_2.py
from biblioteca_examen import SistemaBiblioteca, Libro, Prestamo
from datetime import datetime
class ValidadorBiblioteca:
    def validar_libro(self, titulo, autor, isbn):
        if not titulo or len(titulo.strip()) < 2:
            return "Titulo inválido"
        if not autor or len(autor.strip()) < 3:
            return "Autor inválido"
        if not isbn or len(isbn.strip()) != 13:
            return "ISBN inválido"
        return None
    
    def validar_usuario(self, usuario):
        if not usuario or len(usuario.strip()) < 3:
            return "Usuario inválido"
        return None
    
class RepositorioBiblioteca:
    def __init__(self, ruta="biblioteca.txt"):
        self.ruta = ruta
    def guardar(self, libro, prestamos):
        try:
            with open(self.ruta, "w", encoding="utf-8") as f:
                f.write("Libros: "+str(len(libro)))
                f.write("Prestamos: "+str(len(prestamos)))
            return True
        except:
            return False
        
    def cargar(self):
        try:
            with open(self.ruta, "r", encoding="utf-8") as f:
                data = f.read()
                return True
        except:
                return False
        
class ServicioNotificaciones:
    def enviar_prestamo(self,usuario,titulo_libro):
        print("Notificacion", usuario, "Prestamo de libro:", titulo_libro)

class SistemaBiblioteca(SistemaBiblioteca):
    def __init__(self, validador=None, repositorio=None, notificador=None):
        super().__init__()

        self.validador = validador or ValidadorBiblioteca()
        self.repositorio = repositorio or RepositorioBiblioteca()   
        self.notificador = notificador or ServicioNotificaciones()

    def agregar_libro(self, titulo, autor, isbn):
        error = self.validador.validar_libro(titulo, autor, isbn)
        if error:
            return error

        libro = Libro(self.contador_libro, titulo, autor, isbn, True)
        self.libros.append(libro)
        self.contador_libro += 1

        self.repositorio.guardar(self.libros, self.prestamos)
        return "Libro:"+titulo+ " agregado correctamente"
    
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
            return "Libro no encontrado"
        
        if not libro.disponible:
            return "Libro no disponible"
        
        from datetime import date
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
            return "Préstamo no encontrado"
        
        if prestamo.devuelto:
            return "Libro ya devuelto"

        for libro in self.libros:
            if libro.id == prestamo.libro_id:
                libro.disponible = True
                break

        prestamo.devuelto = True
        self.repositorio.guardar(self.libros, self.prestamos)
        return "Libro devuelto correctamente"