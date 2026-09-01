import bcrypt
def hash_password(password):
    # encode -> to convert password into bytes
    encodedPassword=password.encode()
    salt=bcrypt.gensalt()
    hashedPassword = bcrypt.hashpw(encodedPassword,salt)
    # decode -> to convert bytes to python string
    decodedPassword=hashedPassword.decode()
    return decodedPassword

def verify_password(password,hashedPassword):
    encodedPassword=password.encode()
    encodedHashedPassword=hashedPassword.encode()
    return bcrypt.checkpw(encodedPassword,encodedHashedPassword)





