from pydantic import BaseModel

class Cliente(BaseModel):
    id_cliente: int
    nombre: str
    email: str
    telefono: str

class Vehiculo(BaseModel):
    id_vehiculo: int
    marca: str
    modelo: str
    cliente_id: int

class OrdenServicio(BaseModel):
    id_orden: int
    id_vehiculo: int
    nombre_servicio: str
    folio: str