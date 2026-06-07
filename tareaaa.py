class Smartphone:
    def __init__(self, marca, modelo, capacidad_bateria):
        self.marca = marca                 
        self.modelo = modelo               
        self.bateria = capacidad_bateria   
        self.encendido = False              
    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"✨ El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El telefono ya esta encendido.")
    def hacer_call(self, contacto):
        if not self.encendido:
            print("No puedes llamar, el teléfono esta apagado.")
            return
        if self.bateria >= 10:
            self.bateria -= 10
            print(f"Llamando a {contacto}... (Batería restante: {self.bateria}%)")
        else:
            print("🪫 Bateria muy baja. ¡Por favor carga el telefono!")
    def cargar(self):
        self.bateria = 100
        print(f"El {self.marca} se ha cargado por completo. Bateria: 100%")
mi_telefono = Smartphone("Samsung", "Galaxy S24", 80)
mi_telefono.hacer_call("Mama")
mi_telefono.encender()
mi_telefono.hacer_call("Mama")
mi_telefono.hacer_call("Carlos")
mi_telefono.cargar()