import asyncio
import bleak


class Pulsometro:
    #atr clase
    uuid ="00002a37-0000-1000-8000-00805f934fb" #es un estándar

    def __init__(self, nombre, direccion_mac):
        #atr instancia
        self.nombre=nombre
        self.direccion_mac=direccion_mac


    async def conectar(self):
        async with bleak.BleakClient(self.direccion_mac) as pulsometro:
            if  pulsometro.is_connected==True:
                print(f"Sensor {self.nombre} conectado correctamente!")


    async def lectura_datos(self):
        await bleak.pulsometro.start_notify(self.uuid, callback_pulsometro)


#revisar metodo
def callback_pulsometro(sender, data):
    print({data})
    print("/n")            
        
        



    
