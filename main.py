import random
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Ellipse, Rectangle, Line, Triangle
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.utils import platform

# Resolución panorámica estándar solo para probar en PC (VS Code)
if platform not in ('android', 'ios'):
    Window.size = (900, 450)

class Hormiga(Widget):
    def __init__(self, sonido_salto=None, **kwargs):
        super().__init__(**kwargs)
        self.sonido_salto = sonido_salto
        self.size = (60, 35)
        self.pos = (100, 90)
        self.velocidad_x = 0
        self.velocidad_y = 0
        self.gravedad = -0.8
        self.en_suelo = True
        self.mirando_derecha = True
        self.cargando_comida = False

        with self.canvas:
            self.color_cuerpo = Color(0.55, 0.15, 0.08, 1)
            self.abdomen = Ellipse(pos=(self.x, self.y + 8), size=(24, 18))
            self.torax = Ellipse(pos=(self.x + 20, self.y + 10), size=(16, 14))
            self.cabeza = Ellipse(pos=(self.x + 33, self.y + 12), size=(18, 16))

            Color(1, 1, 1, 1)
            self.ojo = Ellipse(pos=(self.x + 42, self.y + 19), size=(6, 6))

            Color(0.35, 0.08, 0.04, 1)
            self.pata1 = Line(points=[self.x + 22, self.y + 12, self.x + 15, self.y], width=2)
            self.pata2 = Line(points=[self.x + 28, self.y + 12, self.x + 28, self.y], width=2)
            self.pata3 = Line(points=[self.x + 34, self.y + 12, self.x + 41, self.y], width=2)
            self.antena1 = Line(points=[self.x + 46, self.y + 26, self.x + 54, self.y + 34], width=1.5)
            self.antena2 = Line(points=[self.x + 43, self.y + 27, self.x + 49, self.y + 36], width=1.5)

            self.color_comida = Color(0.95, 0.75, 0.1, 0)
            self.comida_visual = Ellipse(pos=(self.x + 15, self.y + 26), size=(22, 16))

        self.bind(pos=self.actualizar_dibujo)

    def actualizar_dibujo(self, *args):
        x, y = self.pos
        if self.mirando_derecha:
            self.abdomen.pos = (x, y + 8)
            self.torax.pos = (x + 20, y + 10)
            self.cabeza.pos = (x + 33, y + 12)
            self.ojo.pos = (x + 42, y + 19)
            self.pata1.points = [x + 22, y + 12, x + 15, y]
            self.pata2.points = [x + 28, y + 12, x + 28, y]
            self.pata3.points = [x + 34, y + 12, x + 41, y]
            self.antena1.points = [x + 46, y + 26, x + 54, y + 34]
            self.antena2.points = [x + 43, y + 27, x + 49, y + 36]
        else:
            self.abdomen.pos = (x + 36, y + 8)
            self.torax.pos = (x + 24, y + 10)
            self.cabeza.pos = (x + 9, y + 12)
            self.ojo.pos = (x + 12, y + 19)
            self.pata1.points = [x + 38, y + 12, x + 45, y]
            self.pata2.points = [x + 32, y + 12, x + 32, y]
            self.pata3.points = [x + 26, y + 12, x + 19, y]
            self.antena1.points = [x + 14, y + 26, x + 6, y + 34]
            self.antena2.points = [x + 17, y + 27, x + 11, y + 36]

        self.comida_visual.pos = (x + 18, y + 26)
        self.color_comida.a = 1 if self.cargando_comida else 0

    def saltar(self):
        if self.en_suelo:
            self.velocidad_y = 12 if self.cargando_comida else 15
            self.en_suelo = False
            if self.sonido_salto:
                self.sonido_salto.stop()
                self.sonido_salto.play()

    def mover(self, ancho_pantalla):
        factor_peso = 0.78 if self.cargando_comida else 1.0
        self.x += self.velocidad_x * factor_peso
        self.y += self.velocidad_y

        if self.x < 0:
            self.x = 0
        if self.x > ancho_pantalla - self.width:
            self.x = ancho_pantalla - self.width

        if self.y > 90:
            self.velocidad_y += self.gravedad
            self.en_suelo = False
        else:
            self.y = 90
            self.velocidad_y = 0
            self.en_suelo = True

class Chapulin(Widget):
    def __init__(self, ancho_pantalla, nivel=1, **kwargs):
        super().__init__(**kwargs)
        self.size = (45, 28)
        self.pos = (ancho_pantalla, 90)
        self.vel_x = -(3.8 + nivel * 0.4)
        self.vel_y = 0
        with self.canvas:
            Color(0.15, 0.75, 0.15, 1)
            self.cuerpo = Ellipse(pos=self.pos, size=(38, 18))
            self.cabeza = Ellipse(pos=(self.x, self.y + 8), size=(15, 15))
            Color(0.08, 0.45, 0.08, 1)
            self.pata = Line(points=[self.x + 25, self.y + 10, self.x + 38, self.y + 26, self.x + 42, self.y], width=2.5)
        self.bind(pos=self.actualizar_dibujo)

    def actualizar_dibujo(self, *args):
        x, y = self.pos
        self.cuerpo.pos = (x + 6, y + 4)
        self.cabeza.pos = (x, y + 8)
        self.pata.points = [x + 25, y + 10, x + 38, y + 26, x + 42, y]

    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y
        if self.y <= 90:
            self.y = 90
            if random.random() < 0.03:
                self.vel_y = 11
            else:
                self.vel_y = 0
        else:
            self.vel_y -= 0.6

class Pajaro(Widget):
    def __init__(self, ancho_pantalla, alto_pantalla, nivel=1, **kwargs):
        super().__init__(**kwargs)
        self.size = (55, 30)
        self.pos = (ancho_pantalla, random.randint(int(alto_pantalla * 0.55), int(alto_pantalla * 0.8)))
        self.vel_x = -(5.5 + nivel * 0.5)
        self.vel_y = -1.7
        with self.canvas:
            Color(0.35, 0.22, 0.12, 1)
            self.cuerpo = Ellipse(pos=self.pos, size=(42, 22))
            Color(0.95, 0.6, 0.05, 1)
            self.pico = Triangle(points=[self.x, self.y + 10, self.x - 12, self.y + 6, self.x, self.y + 3])
            Color(0.25, 0.15, 0.08, 1)
            self.ala = Triangle(points=[self.x + 15, self.y + 15, self.x + 32, self.y + 32, self.x + 35, self.y + 15])
        self.bind(pos=self.actualizar_dibujo)

    def actualizar_dibujo(self, *args):
        x, y = self.pos
        self.cuerpo.pos = (x, y)
        self.pico.points = [x, y + 12, x - 12, y + 8, x, y + 5]
        self.ala.points = [x + 15, y + 15, x + 32, y + 32, x + 35, y + 15]

    def mover(self):
        self.x += self.vel_x
        self.y += self.vel_y
        if self.y < 130:
            self.vel_y = 2.0

class GotaLluvia(Widget):
    def __init__(self, ancho_pantalla, alto_pantalla, nivel=1, **kwargs):
        super().__init__(**kwargs)
        self.size = (10, 22)
        self.pos = (random.randint(140, int(ancho_pantalla - 60)), alto_pantalla)
        self.vel_y = -(6.0 + nivel * 0.5)
        with self.canvas:
            Color(0.1, 0.45, 0.95, 0.85)
            self.gota = Ellipse(pos=self.pos, size=self.size)
        self.bind(pos=self.actualizar_dibujo)

    def actualizar_dibujo(self, *args):
        self.gota.pos = self.pos

    def mover(self):
        self.y += self.vel_y

class JuegoHormiga(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.puntos = 0
        self.vidas = 3
        self.nivel = 1
        self.game_over = False
        self.enemigos = []

        # --- CARGA DE AUDIO ---
        self.musica_fondo = SoundLoader.load('sonidos/musica_fondo.wav')
        if self.musica_fondo:
            self.musica_fondo.loop = True
            self.musica_fondo.volume = 0.45
            self.musica_fondo.play()

        self.sonido_salto = SoundLoader.load('sonidos/salto.wav')
        if self.sonido_salto:
            self.sonido_salto.volume = 0.8

        self.sonido_golpe = SoundLoader.load('sonidos/golpe.wav')
        if self.sonido_golpe:
            self.sonido_golpe.volume = 0.85

        self.sonido_gameover = SoundLoader.load('sonidos/gameover.wav')
        if self.sonido_gameover:
            self.sonido_gameover.volume = 0.9
        # ----------------------

        with self.canvas.before:
            Color(0.55, 0.82, 0.98, 1)
            self.fondo_cielo = Rectangle(pos=(0, 90), size=(Window.width, Window.height - 90))
            Color(0.35, 0.20, 0.08, 1)
            self.fondo_tierra = Rectangle(pos=(0, 0), size=(Window.width, 90))
            Color(0.2, 0.65, 0.22, 1)
            self.fondo_pasto = Rectangle(pos=(0, 82), size=(Window.width, 10))
            # Hormiguero de la Reina (zona segura a la izquierda)
            Color(0.28, 0.14, 0.05, 1)
            Ellipse(pos=(-30, 70), size=(140, 90))
            Color(0.08, 0.04, 0.01, 1)
            Ellipse(pos=(25, 85), size=(40, 35))

        self.comida_suelo = Widget(pos=(Window.width - 90, 92), size=(26, 18))
        with self.comida_suelo.canvas:
            self.color_migaja = Color(0.95, 0.75, 0.1, 1)
            self.migaja_elipse = Ellipse(pos=self.comida_suelo.pos, size=self.comida_suelo.size)
        self.add_widget(self.comida_suelo)

        self.hormiga = Hormiga(sonido_salto=self.sonido_salto)
        self.add_widget(self.hormiga)

        self.hud = Label(
            text="PUNTOS: 0   |   VIDAS: 3   |   NIVEL: 1",
            pos=(0, Window.height - 55),
            size=(Window.width, 45),
            font_size='22sp',
            bold=True,
            color=(0.08, 0.12, 0.2, 1)
        )
        self.add_widget(self.hud)

        self.btn_izq = Button(
            text="<",
            pos=(25, 12),
            size=(85, 65),
            font_size='28sp',
            bold=True,
            background_color=(0.15, 0.15, 0.15, 0.75)
        )
        self.btn_izq.bind(on_press=lambda x: self.mover_izquierda(True))
        self.btn_izq.bind(on_release=lambda x: self.mover_izquierda(False))
        self.add_widget(self.btn_izq)

        self.btn_der = Button(
            text=">",
            pos=(125, 12),
            size=(85, 65),
            font_size='28sp',
            bold=True,
            background_color=(0.15, 0.15, 0.15, 0.75)
        )
        self.btn_der.bind(on_press=lambda x: self.mover_derecha(True))
        self.btn_der.bind(on_release=lambda x: self.mover_derecha(False))
        self.add_widget(self.btn_der)

        self.btn_saltar = Button(
            text="SALTAR",
            pos=(Window.width - 155, 12),
            size=(130, 65),
            font_size='20sp',
            bold=True,
            background_color=(0.1, 0.55, 0.2, 0.85)
        )
        self.btn_saltar.bind(on_press=lambda x: self.hormiga.saltar())
        self.add_widget(self.btn_saltar)

        self.mensaje_centro = Label(
            text="",
            pos=(0, Window.height / 2 + 10),
            size=(Window.width, 60),
            font_size='30sp',
            bold=True,
            color=(0.85, 0.1, 0.1, 1)
        )
        self.add_widget(self.mensaje_centro)

        self.btn_reiniciar = Button(
            text="JUGAR DE NUEVO",
            pos=(Window.width / 2 - 110, Window.height / 2 - 60),
            size=(220, 55),
            font_size='20sp',
            bold=True,
            background_color=(0.85, 0.2, 0.15, 1),
            opacity=0,
            disabled=True
        )
        self.btn_reiniciar.bind(on_press=lambda x: self.reiniciar_juego())
        self.add_widget(self.btn_reiniciar)

        self.bind(size=self.reacomodar_ui)

        if platform not in ('android', 'ios'):
            self._teclado = Window.request_keyboard(self._cerrar_teclado, self)
            if self._teclado:
                self._teclado.bind(on_key_down=self._tecla_presionada)
                self._teclado.bind(on_key_up=self._tecla_soltada)

        Clock.schedule_interval(self.actualizar, 1.0 / 60.0)
        Clock.schedule_interval(self.generar_peligro, 2.1)

    def reacomodar_ui(self, *args):
        self.fondo_cielo.size = (self.width, self.height - 90)
        self.fondo_tierra.size = (self.width, 90)
        self.fondo_pasto.size = (self.width, 10)
        self.hud.pos = (0, self.height - 55)
        self.hud.size = (self.width, 45)
        self.btn_saltar.pos = (self.width - 155, 12)
        self.comida_suelo.pos = (self.width - 90, 92)
        self.migaja_elipse.pos = self.comida_suelo.pos
        self.mensaje_centro.pos = (0, self.height / 2 + 10)
        self.mensaje_centro.size = (self.width, 60)
        self.btn_reiniciar.pos = (self.width / 2 - 110, self.height / 2 - 60)

    def mover_izquierda(self, activo):
        if activo:
            self.hormiga.velocidad_x = -5.5
            self.hormiga.mirando_derecha = False
        elif self.hormiga.velocidad_x < 0:
            self.hormiga.velocidad_x = 0

    def mover_derecha(self, activo):
        if activo:
            self.hormiga.velocidad_x = 5.5
            self.hormiga.mirando_derecha = True
        elif self.hormiga.velocidad_x > 0:
            self.hormiga.velocidad_x = 0

    def _cerrar_teclado(self):
        if self._teclado:
            self._teclado.unbind(on_key_down=self._tecla_presionada)
            self._teclado = None

    def _tecla_presionada(self, teclado, tecla, texto, modificadores):
        if self.game_over and tecla[1] == 'r':
            self.reiniciar_juego()
            return True
        if tecla[1] in ('left', 'a'):
            self.mover_izquierda(True)
        elif tecla[1] in ('right', 'd'):
            self.mover_derecha(True)
        elif tecla[1] in ('spacebar', 'up', 'w'):
            self.hormiga.saltar()
        return True

    def _tecla_soltada(self, teclado, tecla):
        if tecla[1] in ('left', 'a'):
            self.mover_izquierda(False)
        elif tecla[1] in ('right', 'd'):
            self.mover_derecha(False)
        return True

    def generar_peligro(self, dt):
        if self.game_over:
            return
        tipo = random.choice(['chapulin', 'pajaro', 'lluvia'])
        if tipo == 'chapulin':
            enemigo = Chapulin(self.width, self.nivel)
            self.enemigos.append(enemigo)
            self.add_widget(enemigo)
        elif tipo == 'pajaro':
            enemigo = Pajaro(self.width, self.height, self.nivel)
            self.enemigos.append(enemigo)
            self.add_widget(enemigo)
        elif tipo == 'lluvia':
            for _ in range(3 + self.nivel):
                gota = GotaLluvia(self.width, self.height, self.nivel)
                self.enemigos.append(gota)
                self.add_widget(gota)

    def actualizar_hud(self):
        self.hud.text = f"PUNTOS: {self.puntos}   |   VIDAS: {self.vidas}   |   NIVEL: {self.nivel}"

    def reiniciar_juego(self):
        for e in self.enemigos:
            self.remove_widget(e)
        self.enemigos.clear()
        self.puntos = 0
        self.vidas = 3
        self.nivel = 1
        self.game_over = False
        self.hormiga.pos = (100, 90)
        self.hormiga.cargando_comida = False
        self.color_migaja.a = 1
        self.mensaje_centro.text = ""
        self.btn_reiniciar.opacity = 0
        self.btn_reiniciar.disabled = True
        self.actualizar_hud()

        if self.sonido_gameover:
            self.sonido_gameover.stop()
        if self.musica_fondo and self.musica_fondo.state != 'play':
            self.musica_fondo.play()

    def actualizar(self, dt):
        if self.game_over:
            return

        self.hormiga.mover(self.width)

        if not self.hormiga.cargando_comida and self.hormiga.collide_widget(self.comida_suelo):
            self.hormiga.cargando_comida = True
            self.color_migaja.a = 0

        if self.hormiga.cargando_comida and self.hormiga.x <= 65:
            self.hormiga.cargando_comida = False
            self.color_migaja.a = 1
            self.puntos += 100
            self.nivel = 1 + (self.puntos // 300)
            self.actualizar_hud()

        for enemigo in list(self.enemigos):
            enemigo.mover()

            if self.hormiga.x > 75 and self.hormiga.collide_widget(enemigo):
                self.remove_widget(enemigo)
                self.enemigos.remove(enemigo)
                self.vidas -= 1
                self.hormiga.cargando_comida = False
                self.color_migaja.a = 1
                self.hormiga.pos = (60, 90)
                self.actualizar_hud()

                if self.vidas <= 0:
                    self.game_over = True
                    self.mensaje_centro.text = f"GAME OVER - PUNTOS: {self.puntos}"
                    self.btn_reiniciar.opacity = 1
                    self.btn_reiniciar.disabled = False
                    if self.musica_fondo:
                        self.musica_fondo.stop()
                    if self.sonido_gameover:
                        self.sonido_gameover.play()
                else:
                    if self.sonido_golpe:
                        self.sonido_golpe.stop()
                        self.sonido_golpe.play()
                continue

            if enemigo.x < -60 or enemigo.y < 85:
                self.remove_widget(enemigo)
                self.enemigos.remove(enemigo)

class HormigaApp(App):
    def build(self):
        return JuegoHormiga()

if __name__ == '__main__':
    HormigaApp().run()
