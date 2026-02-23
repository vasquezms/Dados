class DadosController:
    """Controlador para manejar la lógica entre el modelo y la vista"""
    
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.resultados = self.model.obtener_todos_resultados()
    
    def mostrar_resultado(self, clave, titulo):
        valor = self.resultados[clave]
        mensaje = f"{titulo}\n\n✅ Total: {valor} resultados"
        self.view.mostrar_mensaje("Resultado", mensaje)
    
    def mostrar_todos(self):
        self.view.crear_ventana_resumen(self.resultados)
