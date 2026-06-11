# Registro del paciente

nombre = input("ingrese nombre del paciente: ")
rut = input ("ingrese rut (sin puntos y con guion, ej: 17306474-8):")
peso = float(input("ingrese peso en kg: "))
estatura = float(input("ingrese la estatura en centimetros: "))
sintoma = input("ingrese sintomatologia (ej: dolor, fiebre, trauma): ").lower

# ID del paciente 

nombre_slice = nombre [:3].upper()
sintoma_slice = sintoma 
rut_numero = rut.split("-")[0]
rut_slice = rut_numero[-2:]
id_paciente = f"{nombre_slice}-{sintoma_slice}-{rut_slice}"

# Calculo de IMC

estatura_m = estatura / 100
IMC = peso / (estatura_m**2)

# Evaluacion de riesgo

paciente_riesgo = (IMC >= 30) or (IMC < 18.5) or (peso < 50)

# Triage

if sintoma == "trauma":
    prioridad = " ** ALTA ** - ** CODIGO ROJO** "
elif sintoma == "dolor":
    if paciente_riesgo:
        prioridad = " ** MEDIA-ALTA** - ** CODIGO NARANJA ** "
    else:
        prioridad = " ** MEDIA ** - ** CODIGO AMARILLO ** "
else:
    prioridad = " ** BAJA ** - ** CODIGO VERDE** "

# Reporte final

print("\n REPORTE TRIAGE CLINICO")
print(f"ID paciente: {id_paciente}")
print(f"IMC calculado: {IMC:.1f}")
print(f"Paciente de riesgo: {paciente_riesgo}")
print(f"Prioridad asignada: {prioridad}")

            
