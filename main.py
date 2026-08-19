from funciones import registrar_usuario, registrar_medidas, promediar_medidas, clasificar_promedio

usuarios = registrar_usuario(30)
medidas = registrar_medidas(200)
promedio = promediar_medidas(medidas)
clasificacion = clasificar_promedio(promedio)
print(clasificacion)