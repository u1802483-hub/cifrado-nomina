# Cifrar Archivos El siguiente script de Python cifrará un archivo utilizando una clave simétrica generada al momento de ejecución. La
# clave se utilizará para cifrar y descifrar el archivo, así que guárdala en un lugar seguro.

# Libreria
# pip install cryptography

from cryptography.fernet import Fernet
import os

def generate_key():
    """
    Genera una clave y la guarda en un archivo.
    """
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    return key

def load_key():
    """
    Carga la clave desde el archivo 'secret.key'.
    """
    return open("secret.key", "rb").read()

def encrypt_file(file_path, key):
    """
    Cifra el archivo.
    """
    f = Fernet(key)
    with open(file_path, "rb") as file:
        # leer los datos del archivo
        file_data = file.read()
    encrypted_data = f.encrypt(file_data)
    # Escribir el archivo cifrado
    with open(file_path, "wb") as file:
        file.write(encrypted_data)

def decrypt_file(file_path, key):
    """
    Descifra el archivo.
    """
    f = Fernet(key)
    with open(file_path, "rb") as file:
        # leer los datos cifrados
        encrypted_data = file.read()
    decrypted_data = f.decrypt(encrypted_data)
    # Escribir el archivo descifrado
    with open(file_path, "wb") as file:
        file.write(decrypted_data)

# Uso
key = generate_key()  # Genera y guarda la clave
file_path = "nomina.txt"  # Cambia esto al archivo que deseas cifrar

encrypt_file(file_path, key)  # Cifra el archivo

decrypt_file(file_path, key)  # Descomenta esta línea para descifrar el archivo