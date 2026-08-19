import random

def registrar_usuario(numero_usuarios):
    usuarios = []
    for _ in range(numero_usuarios):
        usuario = {
            "nombre": input("👋 Ingrese el nombre del usuario: "),
            "correo": input("📩 Ingrese el correo del usuario: "),
            "contraseña": input("🔑 Ingrese la contraseña del usuario: ")

        }
        usuarios.append(usuario)
    return usuarios


def registrar_medidas(numero_medidas):
    medidas = []
    for _ in range(numero_medidas):
        medida= random.randint(1, 450)
        medidas.append(medida)
    return medidas


def promediar_medidas(medidas):
    promedio = sum(medidas) / len(medidas)
    return promedio

def clasificar_promedio(promedio):
    if promedio >0 and promedio <= 250:
        return "Operando a media carga"
    elif promedio >250 and promedio <= 450:
        return "Operando normalmente"
    elif promedio >450:
        return "Alarma, apagar turbina ⚠️"
    else:
        return "Medida inválida"