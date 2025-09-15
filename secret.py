import flask_bcrypt

print(flask_bcrypt.generate_password_hash("maria".encode('utf-8')))