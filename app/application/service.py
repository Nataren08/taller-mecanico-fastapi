from app.persistence.repository import JSONRepository

class TallerService:
    def __init__(self):
        self.repo_cli = JSONRepository('clientes')
        self.repo_veh = JSONRepository('vehiculos')
        self.repo_ord = JSONRepository('ordenes')

    def listar_clientes(self): return self.repo_cli.read()
    
    def crear_cliente(self, cliente): 
        data = self.repo_cli.read()
        data.append(cliente.dict())
        self.repo_cli.save(data)
        return cliente