import bcrypt

# Obtener la contraseña del usuario
incoming_password = input("Ingrese su contraseña: ").encode('UTF -8')
# Crear la Salt
salt = bcrypt.gensalt(rounds=12)
# Hashear la contraseña y agregar el Salt
hashed_password = bcrypt.hashpw(password=incoming_password, salt=salt)
print("Contraseña hasheada:", hashed_password)
# Ingresar nuevamente la contraseña para verificar
confirm_password = input("Confirme su contraseña: ").encode('UTF -8')
# Comparar la contraseñas
if bcrypt.checkpw(confirm_password, hashed_password):
    print("Contraseña verificada correctamente.")
else:
    print("La verificación de la contraseña falló.")