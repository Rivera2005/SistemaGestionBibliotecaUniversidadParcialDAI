from module import Registro_atencion, PrestamoLibro, UsoSalaEstudio

print("===== Registro Biblioteca =====")
registro = Registro_atencion("REG-2026-A","20255763", "AUX_B001", "Luis Rivera")
print(f"Codigo: {registro.codigo}")
print(f"CarnetAlumno: {registro.codigo}")
print(f"Codigo_Bibliotecario: {registro.bibliotecario.codigo_usuario}")
print(f"Nombre Biblotecario: {registro.bibliotecario.nombre_empleado}")
print(f"Estado: {registro.estado}")
print("")
# Instancias los recursos
pretamol1 = PrestamoLibro("L001")
pretamol2 = PrestamoLibro("L002")
pretamol3 = PrestamoLibro("L003")
pretamol4 = PrestamoLibro("L004")
#prestamoS1 = UsoSalaEstudio("S001", 10) # para estado normal
prestamoS1 = UsoSalaEstudio("S001", 11) # para que cambie a estado Suspendido

# Agregar los recursos al registro
registro.cargar_recurso(pretamol1)
registro.cargar_recurso(pretamol2)
registro.cargar_recurso(pretamol3)
registro.cargar_recurso(prestamoS1)

# Mostrar los registros
print("===== Recursos que presto el usuario =====")
registrosE =registro.recursos
sala_espera_10 = False

for reg in registrosE:
    print(f"Codigo Recurso: {reg.codigo} Multa: {reg.multa}")
    if isinstance(reg, UsoSalaEstudio):
        if reg.can_alumnos_espera > 10:
            sala_espera_10 = True
print("")

# Calcular multas:
# agregando dias de retraso
pretamol1.retraso = 1
pretamol2.retraso = 2
#pretamol3.retraso = 3 # para que quede en estado normal
pretamol3.retraso = 20 # para que quede en estado suspendida
prestamoS1.retraso = 1

registro.calcular_multas() ## llamo al metodo para calcular las multas

print("===== MULTAS DE RECURSOS ======")
for reg in registrosE:
    print(f"'Codigo Recurso: {reg.codigo} Multa: {reg.multa}")
print("")

print("====== ESTADO DESPUES DE LAS MULTAS =======")
print(f"Estado: {registro.estado}")
if registro.estado == "CUENTA_SUSPENDIDA":
    print("Motivo:")
    if registro.promedio_multas > 15:
        print(f"- Promedio Multas: {registro.promedio_multas}")
    if sala_espera_10 and "AUX" in registro.bibliotecario.codigo_usuario:
        print("- Tiene una Sala con más de 10 Alumnos en espera y el bibliotecario es personal Auxiliar")

#registro.cargar_recurso(pretamol4) # por si se quiere probrar el value error del 5° recurso agregado


    
