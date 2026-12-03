import asyncio
import bleak


def callback_pulsometro(sender, data):
    print(data)            
        

class Pulsometro:
    #atr clase
    uuid ="00002a37-0000-1000-8000-00805f9b34fb" #es un estándar

    def __init__(self, nombre, direccion_mac):
        #atr instancia
        self.nombre=nombre
        self.direccion_mac=direccion_mac
        self.client = bleak.BleakClient(self.direccion_mac) #creacion obj


    async def conectar(self):
            await self.client.connect()   #establezco la conex
            if  self.client.is_connected:
                print(f"Sensor {self.nombre} conectado correctamente!")
            else:
                print(f"Sensor {self.nombre} NO  conectado")




    async def lectura_datos(self):
        await self.client.start_notify(self.uuid, callback_pulsometro)

        try:
             while self.client.is_connected:
                  await asyncio.sleep(1)

        finally:        #se va a ejecutar siempre. descon de seguridad
             if self.client.is_connected:
                  await self.client.stop_notify(self.uuid)
                  await self.client.disconnect()


        



    
