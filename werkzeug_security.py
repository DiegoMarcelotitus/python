from werkzeug.security import generate_password_hash


hashed=generate_password_hash("hola123")
print(hashed)