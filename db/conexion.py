import os, psycopg2
from urllib.parse import urlparse

def obtener_conexion():
    return psycopg2.connect(
        host= "ep-fancy-firefly-adsw1ns1-pooler.c-2.us-east-1.aws.neon.tech",
        port = 5432,
        database = "neondb",
        user = "neondb_owner",
        password = "npg_YE2zaMQr9quw",
        sslmode = "require",
    )

