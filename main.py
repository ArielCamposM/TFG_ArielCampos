import pulsometro
import asyncio

async def main():
    sensor1 = pulsometro.Pulsometro("Polar H9", "24:AC:AC:25:EB:B2")
    await sensor1.conectar()
    await sensor1.lectura_datos()


#arranca el sistema asíncrono
if __name__=="__main__":
    asyncio.run(main())


 

