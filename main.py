from module import Registro_atencion, PrestamoLibro, UsoSalaEstudio

print("===== Registro Biblioteca =====")
registro = Registro_atencion("REG-2026-A","20255763", "B001", "Tavo")

pretamol1 = PrestamoLibro("L001")

pretamol2 = PrestamoLibro("L002")

pretamol3 = PrestamoLibro("L003")

pretamol4 = PrestamoLibro("L004")

prestamoS1 = UsoSalaEstudio("S001", 10)


registro.cargar_recurso(pretamol1)
registro.cargar_recurso(pretamol2)
registro.cargar_recurso(pretamol3)
registro.cargar_recurso(prestamoS1)

# Mostrar los registros
print("===== Recursos que presto el usuario =====")
registrosE =registro.recursos

for reg in registrosE:
    print(f"Codigo Recurso: {reg.codigo} Multa: {reg.multa}")

print("")

# Calcular multas:
pretamol1.retraso = 1
pretamol2.retraso = 2
pretamol3.retraso = 3
prestamoS1.retraso = 1
registro.calcular_multas()
print("===== MULTAS DE RECURSOS ======")
for reg in registrosE:
    print(f"'Codigo Recurso: {reg.codigo} Multa: {reg.multa}")
print("======================")

registro.cargar_recurso(pretamol4)


    
