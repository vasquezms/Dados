import tkinter as tk
from tkinter import messagebox

class DadosView:
    """Vista para la interfaz gráfica de la aplicación de dados"""
    
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.configurar_ventana()
        self.crear_interfaz()
    
    def configurar_ventana(self):
        self.root.title("Técnicas de Conteo - Dados")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")
    
    def crear_interfaz(self):
        # Título
        titulo = tk.Label(self.root, text="EJERCICIO: DADOS", 
                         font=("Arial", 24, "bold"), bg="#2c3e50", fg="#ecf0f1")
        titulo.pack(pady=20)
        
        subtitulo = tk.Label(self.root, text="Espacio muestral: S = {(b,r) : b,r ∈ {1,...,6}}", 
                            font=("Arial", 12), bg="#2c3e50", fg="#bdc3c7")
        subtitulo.pack(pady=5)
        
        # Frame para botones
        frame_botones = tk.Frame(self.root, bg="#2c3e50")
        frame_botones.pack(pady=20, padx=20, fill="both", expand=True)
        
        opciones = [
            ("Total de resultados posibles", "total"),
            ("Ambos muestran el mismo número", "dobles"),
            ("Suma es 4", "suma_4"),
            ("Suma es 7 u 11", "suma_7_u_11"),
            ("Dado azul muestra 2", "azul_2"),
            ("Al menos uno muestra 2", "al_menos_uno_2"),
            ("Ninguno muestra 2", "ninguno_2"),
            ("Suma es par", "suma_par")
        ]
        
        for texto, clave in opciones:
            btn = tk.Button(frame_botones, text=texto, 
                          command=lambda k=clave, t=texto: self.controller.mostrar_resultado(k, t),
                          font=("Arial", 11), bg="#3498db", fg="white",
                          activebackground="#2980b9", relief="raised",
                          cursor="hand2", width=35, height=1)
            btn.pack(pady=5)
        
        # Botón ver todos
        btn_todos = tk.Button(self.root, text="Ver Todos los Resultados", 
                            command=self.controller.mostrar_todos,
                            font=("Arial", 12, "bold"), bg="#27ae60", fg="white",
                            activebackground="#229954", cursor="hand2", width=30)
        btn_todos.pack(pady=10)
        
        # Botón salir
        btn_salir = tk.Button(self.root, text="Salir", 
                            command=self.root.quit,
                            font=("Arial", 10), bg="#e74c3c", fg="white",
                            activebackground="#c0392b", cursor="hand2", width=15)
        btn_salir.pack(pady=5)
    
    def mostrar_mensaje(self, titulo, mensaje):
        messagebox.showinfo(titulo, mensaje)
    
    def crear_ventana_resumen(self, resultados):
        ventana = tk.Toplevel(self.root)
        ventana.title("Todos los Resultados")
        ventana.geometry("700x500")
        ventana.configure(bg="#34495e")
        
        tk.Label(ventana, text="RESUMEN COMPLETO", 
                font=("Arial", 16, "bold"), bg="#34495e", fg="#ecf0f1").pack(pady=15)
        
        frame = tk.Frame(ventana, bg="#34495e")
        frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        explicaciones = {
            "total": "FÓRMULA: |S| = n × m\n\nPrincipio de multiplicación: 6 × 6 = 36\nDonde n = caras dado azul, m = caras dado rojo",
            "dobles": "FÓRMULA: |A| = n\n\nCasos: {(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)}\nTotal: 6 casos (uno por cada valor)",
            "suma_4": "FÓRMULA: |A| = Σ casos donde b + r = 4\n\nCasos: {(1,3), (2,2), (3,1)}\nTotal: 3 casos",
            "suma_7_u_11": "FÓRMULA: |A ∪ B| = |A| + |B|\n\nSuma 7: {(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)} = 6 casos\nSuma 11: {(5,6), (6,5)} = 2 casos\nTotal: 6 + 2 = 8 casos",
            "azul_2": "FÓRMULA: |A| = 1 × m\n\nCasos: {(2,1), (2,2), (2,3), (2,4), (2,5), (2,6)}\nTotal: 6 casos (dado azul fijo, rojo varía)",
            "al_menos_uno_2": "FÓRMULA: |A ∪ B| = |A| + |B| - |A ∩ B|\n\nAzul=2: 6 casos\nRojo=2: 6 casos\nAmbos=2: 1 caso (2,2)\nTotal: 6 + 6 - 1 = 11 casos",
            "ninguno_2": "FÓRMULA: |A'| = |S| - |A|\n\nComplemento: 36 - 11 = 25 casos\nO directamente: 5 × 5 = 25\n(ambos dados ∈ {1,3,4,5,6})",
            "suma_par": "FÓRMULA: |Par-Par| + |Impar-Impar|\n\nAmbos pares: 3 × 3 = 9 casos\nAmbos impares: 3 × 3 = 9 casos\nTotal: 9 + 9 = 18 casos"
        }
        
        resultados_texto = [
            ("1. Total de resultados posibles:", resultados["total"], "total"),
            ("2. Ambos muestran el mismo número:", resultados["dobles"], "dobles"),
            ("3. Suma es 4:", resultados["suma_4"], "suma_4"),
            ("4. Suma es 7 u 11:", resultados["suma_7_u_11"], "suma_7_u_11"),
            ("5. Dado azul muestra 2:", resultados["azul_2"], "azul_2"),
            ("6. Al menos uno muestra 2:", resultados["al_menos_uno_2"], "al_menos_uno_2"),
            ("7. Ninguno muestra 2:", resultados["ninguno_2"], "ninguno_2"),
            ("8. Suma es par:", resultados["suma_par"], "suma_par")
        ]
        
        for texto, valor, clave in resultados_texto:
            frame_item = tk.Frame(frame, bg="#34495e")
            frame_item.pack(fill="x", pady=5)
            
            lbl = tk.Label(frame_item, text=f"{texto} {valor}", 
                          font=("Arial", 11, "bold"), bg="#34495e", fg="#ecf0f1", anchor="w")
            lbl.pack(side="left", fill="x", expand=True)
            
            btn_info = tk.Button(frame_item, text="?", 
                               command=lambda c=clave: self.mostrar_explicacion(explicaciones[c]),
                               font=("Arial", 9, "bold"), bg="#3498db", fg="white",
                               cursor="hand2", width=3)
            btn_info.pack(side="right")
        
        btn_cerrar = tk.Button(ventana, text="Regresar", 
                              command=ventana.destroy,
                              font=("Arial", 10, "bold"), bg="#e67e22", fg="white",
                              cursor="hand2", width=15)
        btn_cerrar.pack(pady=15)
    
    def mostrar_explicacion(self, explicacion):
        messagebox.showinfo("Explicación", explicacion)
