from peewee import *
import datetime

db = SqliteDatabase('D:\Algoritmos\temporadas\main')


class modelo(Model):
    class meta():
        database = db

class Categoria(modelo):
    nombre = CharField(null=True)
    descripcion = CharField()

class Proveedor(modelo):
    nombre = CharField(null=True)
    telefono = IntegerField(null=True,unique=True)
    gmail = CharField()
    descripcion = CharField()

class Producto(modelo):
    codigoBarras = CharField(primary_key=True)
    nombre = CharField(null = True)
    descripcion = CharField()
    precio = IntegerField(null = True)
    stock = IntegerField(null = True)
    proveedor = ForeignKeyField(Proveedor, backref='Prov')
    categoria = ForeignKeyField(Categoria, backref='Categ')

class Venta(modelo):
    fecha = DateTimeField(default=datetime.now)
    producto = ForeignKeyField(Producto, backref='Product')
    cantidad = IntegerField(null=True)


def inizializar():
    db.connect()
    db.create_tables([Categoria,Proveedor,Producto])