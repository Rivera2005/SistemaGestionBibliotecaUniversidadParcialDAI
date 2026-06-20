from abc import ABC, abstractmethod

class Recurso(ABC):
    def __init__(self, codigo: str):
        self.codigo = codigo
        self.retraso = 0 # es en dias
        self.multa = 0
        
    @abstractmethod
    def penalizacion(self):
        pass

class PrestamoLibro(Recurso):
    def __init__(self, codigo):
        super().__init__(codigo)
    
    def penalizacion(self):
        self.multa = self.retraso * 2.50
        return self.multa
    
class UsoSalaEstudio(Recurso):
    def __init__(self, codigo, can_alumnos_espera: int):
        super().__init__(codigo)
        self.can_alumnos_espera = can_alumnos_espera
        
    factor = 0
        
    def penalizacion(self):
        if self.can_alumnos_espera == 0:
            self.factor = 0
        elif self.can_alumnos_espera <= 3:
            self.factor = 0.80
        elif self.can_alumnos_espera <=  6:
            self.factor = 0.85
        else:
            self.factor = 0.90

        horas_exceso = self.retraso * 24
        self.multa = horas_exceso * self.factor
        return self.multa
    
class Bibliotecario():
    def __init__(self, codigo_usuario: str, nombre_empleado: str):
        self.codigo_usuario = codigo_usuario
        self.nombre_empleado = nombre_empleado
    
class Registro_atencion:
    def __init__(self, codigo: str, carnet_alumno: str, codigo_usuario: str, nombre_empleado: str):
        self.codigo = codigo
        self.carnet_alumno = carnet_alumno
        self.__recursos: list[Recurso] = []
        self.bibliotecario = Bibliotecario(codigo_usuario, nombre_empleado)
        
    @property
    def recursos(self):
        return tuple(self.__recursos)
        
    def cargar_recurso(self, recurso: Recurso):
        simulacion = self.__recursos + [recurso]
        
        if len(simulacion) >= 5:
            raise ValueError("Límite de recursos por atención alcanzado")
        else:
            self.__recursos.append(recurso)
    
    def calcular_multas(self):
        for recur in self.__recursos:
            recur.penalizacion()