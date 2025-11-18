import tkinter as tk
from tkinter import ttk, messagebox
import datetime

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None
    
    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
            return True
        else:
            return self._insertar_recursivo(valor, self.raiz, 1)
    
    def _insertar_recursivo(self, valor, nodo_actual, nivel):
        if nivel > 4:  # Máximo 4 niveles
            return False
        
        if valor < nodo_actual.valor:
            if nodo_actual.izquierdo is None:
                nodo_actual.izquierdo = Nodo(valor)
                return True
            else:
                return self._insertar_recursivo(valor, nodo_actual.izquierdo, nivel + 1)
        elif valor > nodo_actual.valor:
            if nodo_actual.derecho is None:
                nodo_actual.derecho = Nodo(valor)
                return True
            else:
                return self._insertar_recursivo(valor, nodo_actual.derecho, nivel + 1)
        else:
            # Valor duplicado
            return True
    
    def buscar(self, valor):
        return self._buscar_recursivo(valor, self.raiz)
    
    def _buscar_recursivo(self, valor, nodo_actual):
        if nodo_actual is None:
            return False
        if valor == nodo_actual.valor:
            return True
        elif valor < nodo_actual.valor:
            return self._buscar_recursivo(valor, nodo_actual.izquierdo)
        else:
            return self._buscar_recursivo(valor, nodo_actual.derecho)
    
    def preorden(self):
        resultado = []
        self._preorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _preorden_recursivo(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.valor)
            self._preorden_recursivo(nodo.izquierdo, resultado)
            self._preorden_recursivo(nodo.derecho, resultado)
    
    def inorden(self):
        resultado = []
        self._inorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _inorden_recursivo(self, nodo, resultado):
        if nodo:
            self._inorden_recursivo(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self._inorden_recursivo(nodo.derecho, resultado)
    
    def posorden(self):
        resultado = []
        self._posorden_recursivo(self.raiz, resultado)
        return resultado
    
    def _posorden_recursivo(self, nodo, resultado):
        if nodo:
            self._posorden_recursivo(nodo.izquierdo, resultado)
            self._posorden_recursivo(nodo.derecho, resultado)
            resultado.append(nodo.valor)
    
    def limpiar(self):
        self.raiz = None
    
    def obtener_estructura_visual(self):
        """Devuelve una representación textual del árbol"""
        if self.raiz is None:
            return "Árbol vacío"
        
        lineas = []
        self._generar_visualizacion(self.raiz, 0, lineas)
        return "\n".join(lineas)
    
    def _generar_visualizacion(self, nodo, nivel, lineas):
        if nodo is None:
            return
        
        # Procesar hijo derecho primero
        self._generar_visualizacion(nodo.derecho, nivel + 1, lineas)
        
        # Agregar el nodo actual
        indentacion = "    " * nivel
        lineas.append(f"{indentacion}{nodo.valor}")
        
        # Procesar hijo izquierdo
        self._generar_visualizacion(nodo.izquierdo, nivel + 1, lineas)

class VentanaInicio:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Acceso a la Interfaz Gráfica del árbol")
        self.ventana.geometry("400x300")
        self.ventana.configure(bg='#f0f0f0')
        self.ventana.resizable(False, False)
        
        self.crear_widgets()
    
    def crear_widgets(self):
        # Título principal
        titulo = tk.Label(self.ventana, text="Fase4_HernandoRobles", 
                         font=("Arial", 16, "bold"), bg='#f0f0f0')
        titulo.pack(pady=20)
        
        # Frame principal
        frame_principal = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_principal.pack(expand=True)
        
        # Nombre de la aplicación
        lbl_app = tk.Label(frame_principal, text="Aplicación:", 
                          font=("Arial", 12, "bold"), bg='#f0f0f0')
        lbl_app.grid(row=0, column=0, sticky="w", padx=20, pady=5)
        
        lbl_nombre_app = tk.Label(frame_principal, text="Arboles binarios", 
                                 font=("Arial", 12), bg='#f0f0f0')
        lbl_nombre_app.grid(row=0, column=1, sticky="w", padx=20, pady=5)
        
        # Nombre del estudiante
        lbl_est = tk.Label(frame_principal, text="Estudiante:", 
                          font=("Arial", 12, "bold"), bg='#f0f0f0')
        lbl_est.grid(row=1, column=0, sticky="w", padx=20, pady=5)
        
        lbl_nombre_est = tk.Label(frame_principal, text="Hernando Robles", 
                                 font=("Arial", 12), bg='#f0f0f0')
        lbl_nombre_est.grid(row=1, column=1, sticky="w", padx=20, pady=5)
        
        # Fecha
        lbl_fecha = tk.Label(frame_principal, text="Fecha:", 
                            font=("Arial", 12, "bold"), bg='#f0f0f0')
        lbl_fecha.grid(row=2, column=0, sticky="w", padx=20, pady=5)
        
        fecha_actual = datetime.datetime.now().strftime("%d/%m/%Y")
        lbl_fecha_actual = tk.Label(frame_principal, text=fecha_actual, 
                                   font=("Arial", 12), bg='#f0f0f0')
        lbl_fecha_actual.grid(row=2, column=1, sticky="w", padx=20, pady=5)
        
        # Contraseña
        lbl_pass = tk.Label(frame_principal, text="Contraseña:", 
                           font=("Arial", 12, "bold"), bg='#f0f0f0')
        lbl_pass.grid(row=3, column=0, sticky="w", padx=20, pady=15)
        
        self.entry_pass = tk.Entry(frame_principal, show="•", 
                                  font=("Arial", 12), width=15)
        self.entry_pass.grid(row=3, column=1, sticky="w", padx=20, pady=15)
        
        # Botón ingresar
        btn_ingresar = tk.Button(self.ventana, text="Ingresar", 
                                font=("Arial", 12, "bold"),
                                bg='#4CAF50', fg='white',
                                command=self.verificar_contrasena,
                                width=15, height=2)
        btn_ingresar.pack(pady=20)
        
        # Bind Enter key
        self.ventana.bind('<Return>', lambda event: self.verificar_contrasena())
        self.entry_pass.focus()
    
    def verificar_contrasena(self):
        contrasena = self.entry_pass.get()
        if contrasena == "UNAD":
            self.ventana.destroy()
            VentanaPrincipal()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")
            self.entry_pass.delete(0, tk.END)
    
    def ejecutar(self):
        self.ventana.mainloop()

class VentanaPrincipal:
    def __init__(self):
        self.arbol = ArbolBinarioBusqueda()
        self.ventana = tk.Tk()
        self.ventana.title("Interfaz Principal del Árbol Binario de Búsqueda")
        self.ventana.geometry("900x700")
        self.ventana.configure(bg='#f0f0f0')
        
        self.crear_widgets()
        self.actualizar_visualizacion()
    
    def crear_widgets(self):
        # Título
        titulo = tk.Label(self.ventana, text="Árbol Binario de Búsqueda", 
                         font=("Arial", 16, "bold"), bg='#f0f0f0')
        titulo.pack(pady=10)
        
        # Frame de controles
        frame_controles = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_controles.pack(pady=10)
        
        # Entrada de texto
        lbl_valor = tk.Label(frame_controles, text="Valor:", 
                            font=("Arial", 10), bg='#f0f0f0')
        lbl_valor.grid(row=0, column=0, padx=5)
        
        self.entry_valor = tk.Entry(frame_controles, font=("Arial", 10), width=10)
        self.entry_valor.grid(row=0, column=1, padx=5)
        
        # Botones
        btn_agregar = tk.Button(frame_controles, text="Agregar Nodo", 
                               font=("Arial", 10), bg='#2196F3', fg='white',
                               command=self.agregar_nodo)
        btn_agregar.grid(row=0, column=2, padx=5)
        
        btn_buscar = tk.Button(frame_controles, text="Buscar Nodo", 
                              font=("Arial", 10), bg='#FF9800', fg='white',
                              command=self.buscar_nodo)
        btn_buscar.grid(row=0, column=3, padx=5)
        
        btn_limpiar = tk.Button(frame_controles, text="Limpiar", 
                               font=("Arial", 10), bg='#f44336', fg='white',
                               command=self.limpiar_arbol)
        btn_limpiar.grid(row=0, column=4, padx=5)
        
        btn_salir = tk.Button(frame_controles, text="Salir", 
                             font=("Arial", 10), bg='#607D8B', fg='white',
                             command=self.ventana.quit)
        btn_salir.grid(row=0, column=5, padx=5)
        
        # Frame para visualización
        frame_visual = tk.Frame(self.ventana, bg='#f0f0f0')
        frame_visual.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Visualización del árbol
        frame_arbol = tk.LabelFrame(frame_visual, text="Árbol Binario", 
                                   font=("Arial", 10, "bold"),
                                   bg='#f0f0f0')
        frame_arbol.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)
        
        # Text area para mostrar el árbol
        self.text_arbol = tk.Text(frame_arbol, height=15, width=40,
                                 font=("Courier New", 10))
        scroll_arbol = tk.Scrollbar(frame_arbol, orient="vertical", 
                                   command=self.text_arbol.yview)
        self.text_arbol.configure(yscrollcommand=scroll_arbol.set)
        
        self.text_arbol.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_arbol.pack(side="right", fill="y")
        
        # Frame para recorridos
        frame_recorridos = tk.Frame(frame_visual, bg='#f0f0f0')
        frame_recorridos.grid(row=0, column=1, sticky='nsew', padx=5, pady=5)
        
        # Preorden
        frame_preorden = tk.LabelFrame(frame_recorridos, text="Preorden", 
                                      font=("Arial", 10, "bold"),
                                      bg='#f0f0f0')
        frame_preorden.pack(fill='both', expand=True, pady=2)
        
        self.text_preorden = tk.Text(frame_preorden, height=4, width=30,
                                    font=("Arial", 9))
        scroll_preorden = tk.Scrollbar(frame_preorden, orient="vertical", 
                                      command=self.text_preorden.yview)
        self.text_preorden.configure(yscrollcommand=scroll_preorden.set)
        
        self.text_preorden.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_preorden.pack(side="right", fill="y")
        
        # Inorden
        frame_inorden = tk.LabelFrame(frame_recorridos, text="Inorden", 
                                     font=("Arial", 10, "bold"),
                                     bg='#f0f0f0')
        frame_inorden.pack(fill='both', expand=True, pady=2)
        
        self.text_inorden = tk.Text(frame_inorden, height=4, width=30,
                                   font=("Arial", 9))
        scroll_inorden = tk.Scrollbar(frame_inorden, orient="vertical", 
                                     command=self.text_inorden.yview)
        self.text_inorden.configure(yscrollcommand=scroll_inorden.set)
        
        self.text_inorden.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_inorden.pack(side="right", fill="y")
        
        # Posorden
        frame_posorden = tk.LabelFrame(frame_recorridos, text="Posorden", 
                                      font=("Arial", 10, "bold"),
                                      bg='#f0f0f0')
        frame_posorden.pack(fill='both', expand=True, pady=2)
        
        self.text_posorden = tk.Text(frame_posorden, height=4, width=30,
                                    font=("Arial", 9))
        scroll_posorden = tk.Scrollbar(frame_posorden, orient="vertical", 
                                      command=self.text_posorden.yview)
        self.text_posorden.configure(yscrollcommand=scroll_posorden.set)
        
        self.text_posorden.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_posorden.pack(side="right", fill="y")
        
        # Configurar grid weights
        frame_visual.columnconfigure(0, weight=3)
        frame_visual.columnconfigure(1, weight=1)
        frame_visual.rowconfigure(0, weight=1)
        
        # Bind Enter key
        self.ventana.bind('<Return>', lambda event: self.agregar_nodo())
        self.entry_valor.focus()
    
    def actualizar_visualizacion(self):
        # Actualizar representación del árbol
        estructura = self.arbol.obtener_estructura_visual()
        self.text_arbol.delete(1.0, tk.END)
        self.text_arbol.insert(1.0, estructura)
        
        # Actualizar recorridos
        preorden = self.arbol.preorden()
        self.text_preorden.delete(1.0, tk.END)
        self.text_preorden.insert(1.0, ' '.join(map(str, preorden)))
        
        inorden = self.arbol.inorden()
        self.text_inorden.delete(1.0, tk.END)
        self.text_inorden.insert(1.0, ' '.join(map(str, inorden)))
        
        posorden = self.arbol.posorden()
        self.text_posorden.delete(1.0, tk.END)
        self.text_posorden.insert(1.0, ' '.join(map(str, posorden)))
    
    def agregar_nodo(self):
        valor_texto = self.entry_valor.get()
        
        if not valor_texto:
            messagebox.showerror("Error", "Ingrese un valor")
            return
        
        try:
            valor = int(valor_texto)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero")
            return
        
        if self.arbol.insertar(valor):
            self.actualizar_visualizacion()
            self.entry_valor.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "No se puede agregar el nodo. Se ha alcanzado el nivel máximo (4 niveles)")
    
    def buscar_nodo(self):
        valor_texto = self.entry_valor.get()
        
        if not valor_texto:
            messagebox.showerror("Error", "Ingrese un valor para buscar")
            return
        
        try:
            valor = int(valor_texto)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero")
            return
        
        if self.arbol.buscar(valor):
            messagebox.showinfo("Búsqueda", f"El valor {valor} existe en el árbol")
        else:
            messagebox.showinfo("Búsqueda", f"Valor {valor} no existe en el árbol")
    
    def limpiar_arbol(self):
        self.arbol.limpiar()
        self.actualizar_visualizacion()
        self.entry_valor.delete(0, tk.END)
    
    def ejecutar(self):
        self.ventana.mainloop()

# Ejecutar la aplicación
if __name__ == "__main__":
    app_inicio = VentanaInicio()
    app_inicio.ejecutar()