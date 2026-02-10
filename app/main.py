from fastapi import FastAPI
from app.domain.models import Cliente
from app.application.service import TallerService

app = FastAPI(title='Taller Mecanico CDM')
service = TallerService()

@app.get('/clientes/')
def get_clientes(): return service.listar_clientes()

@app.post('/clientes/')
def add_cliente(c: Cliente): return service.crear_cliente(c)