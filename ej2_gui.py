"""
Ejercicio 2: Aplicación Gráfica - Simulador de Batalla Naval con Tkinter y Pygame
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import random
import math

# Importar las clases del Ejercicio 1
from ej1_consola import (
    Fragata, Corbeta, Submarino, Flota, Capitan,
    SistemaArmas, SistemaSensores
)

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
    print("Advertencia: pygame no instalado. Los sonidos no estarán disponibles.")


class PlataformaGrafica:
    """Representa una plataforma en el canvas con posición y movimiento"""
    def __init__(self, plataforma, x, y, color, icono_char):
        self.plataforma = plataforma
        self.x = x
        self.y = y
        self.color = color
        self.icono_char = icono_char
        self.canvas_id = None
        self.velocidad_movimiento = 10

    def dibujar(self, canvas):
        """Dibuja la plataforma en el canvas"""
        radio = 20
        self.canvas_id = canvas.create_oval(
            self.x - radio, self.y - radio,
            self.x + radio, self.y + radio,
            fill=self.color, outline="black", width=2
        )
        # Etiqueta
        canvas.create_text(
            self.x, self.y,
            text=self.icono_char,
            font=("Arial", 12, "bold"),
            fill="white"
        )

    def mover(self, dx, dy, canvas_width=800, canvas_height=600):
        """Mueve la plataforma dentro del canvas"""
        self.x += dx
        self.y += dy
        # Limitar al canvas
        self.x = max(20, min(self.x, canvas_width - 20))
        self.y = max(20, min(self.y, canvas_height - 20))

    def distancia_a(self, otra_plataforma):
        """Calcula distancia a otra plataforma"""
        dx = self.x - otra_plataforma.x
        dy = self.y - otra_plataforma.y
        return math.sqrt(dx**2 + dy**2)


class SimuladorBatallaNaval:
    """Aplicación principal de simulador de batalla naval"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Batalla Naval")
        self.root.geometry("1200x700")
        self.root.resizable(False, False)

        # Inicializar pygame para sonidos (si está disponible)
        if PYGAME_AVAILABLE:
            try:
                pygame.mixer.init()
                self.sonidos = self._cargar_sonidos()
            except Exception as e:
                print(f"Error al inicializar sonidos: {e}")
                self.sonidos = {}
        else:
            self.sonidos = {}

        # Crear plataformas
        self._crear_plataformas()

        # Crear interfaz
        self._crear_interfaz()

        # Variables de estado
        self.contactos = []
        self.animaciones_proyectiles = []

        # Loop de actualización
        self.actualizar()

    def _cargar_sonidos(self):
        """Carga archivos de sonido (usa sonidos simulados si no existen)"""
        sonidos = {}
        try:
            # Crear sonidos simulados usando genera de frecuencia
            # En un caso real, se cargarían archivos .wav o .mp3
            print("Sonidos cargados (simulados)")
        except Exception as e:
            print(f"Error al cargar sonidos: {e}")
        return sonidos

    def _reproducir_sonido(self, tipo_sonido):
        """Reproduce un sonido según el tipo"""
        if PYGAME_AVAILABLE and pygame.mixer.get_init():
            try:
                if tipo_sonido == "misil_aa":
                    self._generar_sonido_misil()
                elif tipo_sonido == "torpedo":
                    self._generar_sonido_torpedo()
                elif tipo_sonido == "ping":
                    self._generar_sonido_ping()
                elif tipo_sonido == "explosion":
                    self._generar_sonido_explosion()
            except Exception as e:
                print(f"Error al reproducir sonido: {e}")

    def _generar_sonido_misil(self):
        """Genera un sonido simple de lanzamiento de misil"""
        if PYGAME_AVAILABLE:
            try:
                # Crear array de sonido (0.2 segundos, 22050 Hz)
                sample_rate = 22050
                duration = int(0.2 * sample_rate)
                # Generar ondas de diferentes frecuencias
                import array
                sound_data = array.array('h', [int(32767 * 0.3 * (
                    math.sin(2.0 * math.pi * 800 * i / sample_rate) +
                    math.sin(2.0 * math.pi * 1200 * i / sample_rate)
                )) for i in range(duration)])
                sound = pygame.sndarray.make_sound(sound_data)
                sound.play()
            except Exception:
                pass

    def _generar_sonido_torpedo(self):
        """Genera un sonido simple de lanzamiento de torpedo"""
        if PYGAME_AVAILABLE:
            try:
                sample_rate = 22050
                duration = int(0.3 * sample_rate)
                import array
                sound_data = array.array('h', [int(32767 * 0.2 * (
                    math.sin(2.0 * math.pi * 300 * i / sample_rate) +
                    0.5 * math.sin(2.0 * math.pi * 450 * i / sample_rate)
                )) for i in range(duration)])
                sound = pygame.sndarray.make_sound(sound_data)
                sound.play()
            except Exception:
                pass

    def _generar_sonido_ping(self):
        """Genera un sonido de ping de sonar"""
        if PYGAME_AVAILABLE:
            try:
                sample_rate = 22050
                duration = int(0.1 * sample_rate)
                import array
                sound_data = array.array('h', [int(32767 * 0.15 * (
                    math.sin(2.0 * math.pi * 600 * i / sample_rate)
                )) for i in range(duration)])
                sound = pygame.sndarray.make_sound(sound_data)
                sound.play()
            except Exception:
                pass

    def _generar_sonido_explosion(self):
        """Genera un sonido simple de explosión"""
        if PYGAME_AVAILABLE:
            try:
                sample_rate = 22050
                duration = int(0.5 * sample_rate)
                import array
                # Generar ruido blanco con decaimiento
                import random as rnd
                sound_data = array.array('h', [int(32767 * 0.3 * (1 - i/duration) * (rnd.random() - 0.5))
                                               for i in range(duration)])
                sound = pygame.sndarray.make_sound(sound_data)
                sound.play()
            except Exception:
                pass

    def _crear_plataformas(self):
        """Crea las plataformas navales"""
        # Fragata
        self.fragata_obj = Fragata(
            nombre="F-101 Cervera",
            pais="España",
            eslora=140.5,
            desplazamiento=4500,
            velocidadMaxima=28.0,
            misilesAntiaereos=6,
            helicopterosEmb=1,
            rolPrincipal="AA"
        )
        self.fragata_grafica = PlataformaGrafica(self.fragata_obj, 200, 150, "#0066FF", "F")

        # Corbeta
        self.corbeta_obj = Corbeta(
            nombre="C-201 Descubierta",
            pais="España",
            eslora=85.0,
            desplazamiento=1500,
            velocidadMaxima=25.0,
            misilesAntibuque=4,
            autonomiaDias=15
        )
        self.corbeta_grafica = PlataformaGrafica(self.corbeta_obj, 400, 300, "#00AA00", "C")

        # Submarino
        self.submarino_obj = Submarino(
            nombre="S-301 Isaac Peral",
            pais="España",
            eslora=70.0,
            desplazamiento=2200,
            velocidadMaxima=20.0,
            profundidadMaxima=400,
            tipoPropulsion="nuclear",
            tubosLanzatorpedos=6
        )
        self.submarino_grafica = PlataformaGrafica(self.submarino_obj, 600, 200, "#FF0000", "S")

        # Capitán y Flota
        capitan = Capitan("Luis García López", "Capitán de Fragata", 15)
        capitan.asumirMando(self.fragata_obj)

        self.flota = Flota("Flota Atlántica", "Atlántico Norte")
        self.flota.agregarPlataforma(self.fragata_obj)
        self.flota.agregarPlataforma(self.corbeta_obj)
        self.flota.agregarPlataforma(self.submarino_obj)

        self.plataformas_graficas = [
            self.fragata_grafica,
            self.corbeta_grafica,
            self.submarino_grafica
        ]

    def _crear_interfaz(self):
        """Crea la interfaz gráfica"""
        # Frame principal
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Frame izquierda (Canvas)
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tk.Label(left_frame, text="ZONA DE COMBATE", font=("Arial", 14, "bold")).pack()
        self.canvas = tk.Canvas(left_frame, width=800, height=600, bg="lightblue", relief="sunken", bd=2)
        self.canvas.pack()

        # Frame derecha (Información y Botones)
        right_frame = tk.Frame(main_frame, width=350)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=10)
        right_frame.pack_propagate(False)

        # Panel de información
        info_label = tk.Label(right_frame, text="INFORMACIÓN", font=("Arial", 12, "bold"))
        info_label.pack()

        self.info_text = scrolledtext.ScrolledText(right_frame, height=15, width=40, font=("Courier", 9))
        self.info_text.pack(fill=tk.BOTH, expand=True)

        # Botones de Movimiento
        mov_frame = tk.LabelFrame(right_frame, text="MOVIMIENTO", font=("Arial", 10, "bold"))
        mov_frame.pack(fill=tk.X, pady=10)

        tk.Button(mov_frame, text="Fragata ↑", command=lambda: self._mover_fragata(0, -20)).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(mov_frame, text="Fragata ↓", command=lambda: self._mover_fragata(0, 20)).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(mov_frame, text="Corbeta ↑", command=lambda: self._mover_corbeta(0, -20)).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(mov_frame, text="Corbeta ↓", command=lambda: self._mover_corbeta(0, 20)).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(mov_frame, text="Submarino ↑", command=lambda: self._mover_submarino(0, -20)).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(mov_frame, text="Submarino ↓", command=lambda: self._mover_submarino(0, 20)).pack(fill=tk.X, padx=2, pady=2)

        # Botones de Acciones
        acc_frame = tk.LabelFrame(right_frame, text="ACCIONES", font=("Arial", 10, "bold"))
        acc_frame.pack(fill=tk.X, pady=10)

        tk.Button(acc_frame, text="Fragata: Misil AA", command=self._fragata_disparar).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(acc_frame, text="Corbeta: Misil Antibuque", command=self._corbeta_disparar).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(acc_frame, text="Submarino: Torpedo", command=self._submarino_disparar).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(acc_frame, text="Escanear Sensores", command=self._escanear).pack(fill=tk.X, padx=2, pady=2)

        # Botones de Sistema
        sys_frame = tk.LabelFrame(right_frame, text="SISTEMA", font=("Arial", 10, "bold"))
        sys_frame.pack(fill=tk.X, pady=10)

        tk.Button(sys_frame, text="Simular Daño", command=self._simular_danio).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(sys_frame, text="Orden Ataque", command=self._orden_ataque).pack(fill=tk.X, padx=2, pady=2)
        tk.Button(sys_frame, text="Ver Flota", command=self._ver_flota).pack(fill=tk.X, padx=2, pady=2)

    def _mover_fragata(self, dx, dy):
        self.fragata_grafica.mover(dx, dy)
        self._actualizar_canvas()

    def _mover_corbeta(self, dx, dy):
        self.corbeta_grafica.mover(dx, dy)
        self._actualizar_canvas()

    def _mover_submarino(self, dx, dy):
        self.submarino_grafica.mover(dx, dy)
        self._actualizar_canvas()

    def _actualizar_canvas(self):
        """Redibuja el canvas"""
        self.canvas.delete("all")
        
        # Dibujar plataformas
        for p_grafica in self.plataformas_graficas:
            p_grafica.dibujar(self.canvas)

        # Dibujar líneas de contacto detectado
        for contacto in self.contactos:
            self.canvas.create_line(
                contacto[0].x, contacto[0].y,
                contacto[1].x, contacto[1].y,
                fill="red", width=2, dash=(4, 4)
            )

        # Dibujar proyectiles animados
        for proj in self.animaciones_proyectiles:
            self.canvas.create_line(
                proj['x_inicio'], proj['y_inicio'],
                proj['x'], proj['y'],
                fill="yellow", width=2
            )

        # Actualizar información
        self._actualizar_info()

    def _actualizar_info(self):
        """Actualiza el panel de información"""
        self.info_text.delete(1.0, tk.END)
        
        info = "=" * 40 + "\n"
        info += "ESTADO ACTUAL DE PLATAFORMAS\n"
        info += "=" * 40 + "\n\n"

        for p_grafica in self.plataformas_graficas:
            p = p_grafica.plataforma
            info += f"{p.nombre}\n"
            info += f"  Tipo: {type(p).__name__}\n"
            info += f"  Integridad: {p._integridad}%\n"
            info += f"  Posición: ({int(p_grafica.x)}, {int(p_grafica.y)})\n"
            if isinstance(p, Submarino):
                info += f"  Estado: {'SUMERGIDO' if p.profundido else 'SUPERFICIE'}\n"
            info += f"  Armas: M:{p.sistema_armas.numMisiles} T:{p.sistema_armas.numTorpedos}\n"
            info += f"  Radar: {'✓' if p.sistema_sensores.tieneRadar else '✗'}\n"
            info += f"  Sonar: {'✓' if p.sistema_sensores.tieneSonar else '✗'}\n"
            info += "\n"

        if self.contactos:
            info += "CONTACTOS DETECTADOS:\n"
            for i, (p1, p2) in enumerate(self.contactos):
                info += f"  {i+1}. {p1.nombre} <-> {p2.nombre}\n"

        self.info_text.insert(1.0, info)

    def _escanear(self):
        """Escanea plataformas para detectar contactos"""
        self.contactos = []
        distancia_deteccion = 150

        for i, p1_grafica in enumerate(self.plataformas_graficas):
            for p2_grafica in self.plataformas_graficas[i+1:]:
                dist = p1_grafica.distancia_a(p2_grafica)
                if dist < distancia_deteccion:
                    self.contactos.append((p1_grafica.plataforma, p2_grafica.plataforma))
                    self._reproducir_sonido("ping")

        if self.contactos:
            messagebox.showinfo("Sensores", f"¡{len(self.contactos)} contacto(s) detectado(s)!")
        else:
            messagebox.showinfo("Sensores", "No hay contactos en rango")

        self._actualizar_canvas()

    def _fragata_disparar(self):
        """Fragata dispara misil AA"""
        if self.fragata_obj.dispararMisilAA():
            self._reproducir_sonido("misil_aa")
            self._animar_disparo(self.fragata_grafica, self.corbeta_grafica)
        self._actualizar_canvas()

    def _corbeta_disparar(self):
        """Corbeta dispara misil antibuque"""
        if self.corbeta_obj.dispararMisilAntibuque():
            self._reproducir_sonido("misil_aa")
            self._animar_disparo(self.corbeta_grafica, self.submarino_grafica)
        self._actualizar_canvas()

    def _submarino_disparar(self):
        """Submarino lanza torpedo"""
        if self.submarino_obj.lanzarTorpedo():
            self._reproducir_sonido("torpedo")
            self._animar_disparo(self.submarino_grafica, self.fragata_grafica)
        self._actualizar_canvas()

    def _animar_disparo(self, origen, destino, duracion=10):
        """Anima un proyectil entre dos plataformas"""
        self.animaciones_proyectiles.append({
            'x_inicio': origen.x,
            'y_inicio': origen.y,
            'x': origen.x,
            'y': origen.y,
            'destino_x': destino.x,
            'destino_y': destino.y,
            'duracion': duracion,
            'paso': 0
        })

    def _simular_danio(self):
        """Aplica daño a una plataforma aleatoria"""
        plataforma_afectada = random.choice(self.plataformas_graficas)
        danio = random.randint(10, 50)
        plataforma_afectada.plataforma.recibirDanio(danio)
        self._reproducir_sonido("explosion")
        self._actualizar_canvas()
        messagebox.showinfo("Daño", f"{plataforma_afectada.plataforma.nombre}\nrecibió {danio} de daño!")

    def _orden_ataque(self):
        """Ejecuta orden de ataque coordinada"""
        self.flota.ordenarAtaque()
        self._reproducir_sonido("misil_aa")
        self._reproducir_sonido("torpedo")
        self._actualizar_canvas()
        messagebox.showinfo("Ataque", "¡Orden de ataque ejecutada!")

    def _ver_flota(self):
        """Muestra información de la flota en una ventana emergente"""
        info = "FLOTA: " + self.flota.nombre + "\n"
        info += "Zona: " + self.flota.zonaOperacion + "\n"
        info += "Plataformas: " + str(len(self.flota.plataformas)) + "\n\n"

        for i, p in enumerate(self.flota.plataformas, 1):
            info += f"{i}. {p.nombre}\n"
            info += f"   Integridad: {p._integridad}%\n"
            info += f"   Capitán: {p.capitan.nombre if p.capitan else 'Sin asignar'}\n\n"

        messagebox.showinfo("Información de Flota", info)

    def actualizar(self):
        """Loop de actualización principal"""
        # Actualizar animaciones de proyectiles
        proyectiles_completados = []
        for i, proj in enumerate(self.animaciones_proyectiles):
            proj['paso'] += 1
            prog = proj['paso'] / proj['duracion']
            proj['x'] = proj['x_inicio'] + (proj['destino_x'] - proj['x_inicio']) * prog
            proj['y'] = proj['y_inicio'] + (proj['destino_y'] - proj['y_inicio']) * prog

            if prog >= 1.0:
                proyectiles_completados.append(i)

        # Remover proyectiles completados
        for i in reversed(proyectiles_completados):
            self.animaciones_proyectiles.pop(i)

        self._actualizar_canvas()

        # Programar siguiente actualización
        self.root.after(50, self.actualizar)


def main():
    root = tk.Tk()
    app = SimuladorBatallaNaval(root)
    root.mainloop()


if __name__ == '__main__':
    main()
