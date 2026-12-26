import tkinter as tk


class Tamagotchi:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Mi Tamagotchi")
        ventana.resizable(False, False)

        self.cara = tk.Label(ventana, font=("Courier", 32))
        self.cara.pack(padx=40, pady=15)
        self.estado = tk.Label(ventana, font=("Arial", 12), justify="left")
        self.estado.pack()
        self.mensaje = tk.Label(ventana, font=("Arial", 11, "italic"))
        self.mensaje.pack(pady=8)

        botones = tk.Frame(ventana)
        botones.pack(pady=10)
        acciones = [("Comer", self.comer), ("Jugar", self.jugar),
                    ("Dormir", self.dormir), ("Reiniciar", self.reiniciar)]
        for texto, funcion in acciones:
            tk.Button(botones, text=texto, width=9,
                      command=funcion).pack(side="left", padx=4)

        self.reloj = None
        self.reiniciar()

    def reiniciar(self):
        if self.reloj:
            self.ventana.after_cancel(self.reloj)
        # 100 es lo mejor, 0 es lo peor
        self.comida = self.felicidad = self.energia = 80
        self.edad = 0
        self.vivo = True
        self.mensaje.config(text="¡Ha nacido tu mascota!")
        self.actualizar()
        self.reloj = self.ventana.after(3000, self.pasar_tiempo)

    def pasar_tiempo(self):
        self.edad += 1
        self.cambiar(comida=-5, felicidad=-4, energia=-3)
        if self.vivo:
            self.reloj = self.ventana.after(1000, self.pasar_tiempo)

    def cambiar(self, comida=0, felicidad=0, energia=0):
        limitar = lambda valor: max(0, min(100, valor))
        self.comida = limitar(self.comida + comida)
        self.felicidad = limitar(self.felicidad + felicidad)
        self.energia = limitar(self.energia + energia)
        if min(self.comida, self.felicidad, self.energia) == 0:
            self.vivo = False
            self.mensaje.config(text="Tu mascota se fue pa la Havana.")
        self.actualizar()

    def comer(self):
        if self.vivo:
            self.mensaje.config(text="¡Ñam, ñam!")
            self.cambiar(comida=20)

    def jugar(self):
        if not self.vivo:
            return
        if self.energia <= 15:
            self.mensaje.config(text="Está muy cansado para jugar.")
            return
        self.mensaje.config(text="¡Qué divertido!")
        self.cambiar(felicidad=20, energia=-10, comida=-5)

    def dormir(self):
        if self.vivo:
            self.mensaje.config(text="Zzz...")
            self.cambiar(energia=30, comida=-5)

    def actualizar(self):
        peor = min(self.comida, self.felicidad, self.energia)
        if not self.vivo:
            cara = "(x_x)"
        elif peor < 30:
            cara = "(;_;)"
        elif peor < 60:
            cara = "(-_-)"
        else:
            cara = "(^o^)"
        self.cara.config(text=cara)
        self.estado.config(text=f"Comida: {self.comida}\n"
                                f"Felicidad: {self.felicidad}\n"
                                f"Energía: {self.energia}\n"
                                f"Edad: {self.edad}")


if __name__ == "__main__":
    ventana = tk.Tk()
    Tamagotchi(ventana)
    ventana.mainloop()
