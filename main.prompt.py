import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# Configuración del Tema
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class LimiteApp(ctk.CTk):
    """
    Aplicación CustomTkinter para ilustrar el límite de f(x) = sin(x)/x.
    """
    def __init__(self):
        super().__init__()

        # --- Configuración de la Ventana Principal ---
        self.title("Ilustración Interactiva de Límites (lim sin(x)/x)")
        self.geometry("850x600")
        self.resizable(False, False)

        # La función a graficar (lim sin(x)/x cuando x -> 0 = 1)
        self.funcion = lambda x: np.sin(x) / x
        
        # Valor inicial para el zoom (rango del eje X)
        self.rango_x = 4.0

        # --- Estructura de la Interfaz ---
        
        # Frame de Control Lateral (Slider y Etiquetas)
        self.frame_control = ctk.CTkFrame(self, width=250, corner_radius=10)
        self.frame_control.pack(side="left", fill="y", padx=20, pady=20)
        
        # Frame para el Gráfico
        self.frame_grafico = ctk.CTkFrame(self, corner_radius=10)
        self.frame_grafico.pack(side="right", fill="both", expand=True, padx=(0, 20), pady=20)
        
        # --- Elementos del Frame de Control ---
        
        ctk.CTkLabel(self.frame_control, 
                     text="CONCEPTO DE LÍMITE", 
                     font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(20, 5))
        
        ctk.CTkLabel(self.frame_control, 
                     text="Función: f(x) = sin(x) / x", 
                     font=ctk.CTkFont(size=14)).pack(pady=5)
        
        ctk.CTkLabel(self.frame_control, 
                     text="Límite: lim (x→0) f(x) = 1", 
                     font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(5, 20))
        
        # Título del Slider
        ctk.CTkLabel(self.frame_control, 
                     text="Rango de Visualización ($\epsilon$):", 
                     font=ctk.CTkFont(size=14)).pack(pady=(10, 5))
        
        # Etiqueta para mostrar el valor actual del rango
        self.label_rango = ctk.CTkLabel(self.frame_control, text=f"[-{self.rango_x:.2f}, {self.rango_x:.2f}]", font=ctk.CTkFont(size=16, weight="bold"))
        self.label_rango.pack(pady=5)

        # Slider (Botón Arrastrable) para el Zoom
        # El rango del slider va de 0.01 (máximo zoom) a 4.0 (zoom inicial)
        self.slider_zoom = ctk.CTkSlider(self.frame_control, 
                                         from_=0.01, 
                                         to=4.0, 
                                         command=self.actualizar_zoom,
                                         orientation="horizontal",
                                         width=200)
        self.slider_zoom.set(self.rango_x)
        self.slider_zoom.pack(pady=20)
        
        ctk.CTkLabel(self.frame_control, text="Mover a la izquierda: Más zoom").pack()
        ctk.CTkLabel(self.frame_control, text="Mover a la derecha: Menos zoom").pack()

        # Botón de Reset
        self.btn_reset = ctk.CTkButton(self.frame_control, text="Restablecer Zoom", command=self.restablecer_zoom)
        self.btn_reset.pack(pady=30)
        
        # --- Inicializar Gráfico ---
        self.crear_grafico()


    def crear_grafico(self):
        """Inicializa el gráfico de Matplotlib dentro del Frame de CTk."""
        
        # Crear la figura de Matplotlib
        self.fig, self.ax = plt.subplots(figsize=(6, 5))
        self.fig.patch.set_facecolor('#242424') # Fondo oscuro CTk
        self.ax.set_facecolor('#242424') # Fondo del área de la gráfica
        
        # Configurar colores de Matplotlib para que coincidan con el tema oscuro
        plt.rcParams['text.color'] = 'white'
        self.ax.tick_params(axis='x', colors='white')
        self.ax.tick_params(axis='y', colors='white')
        self.ax.spines['left'].set_color('white')
        self.ax.spines['bottom'].set_color('white')
        self.ax.spines['right'].set_color('white')
        self.ax.spines['top'].set_color('white')

        # Inicializar el Canvas de Matplotlib para Tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.frame_grafico)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill="both", expand=True)

        # Dibujar el gráfico inicial
        self.dibujar_grafico()

    def dibujar_grafico(self):
        """Dibuja y actualiza la función con el rango de zoom actual."""
        
        self.ax.clear() # Limpiar el gráfico anterior

        # 1. Definir el dominio X para la función (excluyendo el cero exacto)
        x_neg = np.linspace(-self.rango_x, -1e-8, 500)
        x_pos = np.linspace(1e-8, self.rango_x, 500)
        
        # 2. Trazar la función
        self.ax.plot(x_neg, self.funcion(x_neg), color='#4CAF50', linewidth=2, label="$f(x) = \\frac{\\sin(x)}{x}$")
        self.ax.plot(x_pos, self.funcion(x_pos), color='#4CAF50', linewidth=2)

        # 3. Marcar el Límite (el punto 'agujero')
        # El límite es 1, aunque la función no está definida en x=0
        self.ax.scatter(0, 1, color='#FFA000', s=150, marker='o', 
                        edgecolors='white', linewidths=2, label="Límite L=1")
        
        # 4. Trazar líneas de referencia del límite
        self.ax.axhline(1.0, color='#FFA000', linestyle='--', linewidth=1)
        self.ax.axvline(0.0, color='gray', linestyle=':', linewidth=0.5)

        # 5. Configuración de Ejes y Títulos
        self.ax.set_title(f"Visualización en el Rango [$-\\epsilon$, $\\epsilon$]", fontsize=14)
        self.ax.set_xlabel("Eje X", fontsize=12)
        self.ax.set_ylabel("Eje Y", fontsize=12)
        self.ax.legend(loc='lower right')
        
        # Asegurar que el eje Y se centre alrededor de 1
        self.ax.set_ylim(0, 1.1) 
        self.ax.set_xlim(-self.rango_x, self.rango_x)

        # Redibujar el canvas
        self.canvas.draw()

    def actualizar_zoom(self, valor_slider):
        """Maneja el evento del slider para actualizar el rango de visualización."""
        
        self.rango_x = valor_slider
        # Actualizar etiqueta de rango
        self.label_rango.configure(text=f"[-{self.rango_x:.2f}, {self.rango_x:.2f}]")
        # Redibujar el gráfico con el nuevo zoom
        self.dibujar_grafico()

    def restablecer_zoom(self):
        """Restablece el slider a su posición inicial."""
        self.slider_zoom.set(4.0)
        self.actualizar_zoom(4.0) # Llamar a la función de actualización con el valor inicial

# --- Ejecución ---
if __name__ == "__main__":
    app = LimiteApp()
    app.mainloop()