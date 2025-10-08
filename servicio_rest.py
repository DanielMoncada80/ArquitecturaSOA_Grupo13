# servicio_rest.py
from fastapi import FastAPI, UploadFile
import pandas as pd
import sqlalchemy as sal
import io, os

app = FastAPI()

# Endpoint para procesar el archivo .TXT
@app.post("/procesar-archivo/")
async def procesar_archivo(file: UploadFile):
    try:
        # Leer el archivo recibido
        contenido = await file.read()
        data = io.BytesIO(contenido)
        df = pd.read_csv(data, sep='|')

        # Conexión a la base de datos (Azure SQL, por ejemplo)
        engine = sal.create_engine(os.getenv('BaseDeDatos'))
        df.to_sql('planillas', con=engine, if_exists='append', index=False)

        return {"mensaje": "Archivo procesado exitosamente", "filas": len(df)}
    except Exception as e:
        return {"error": str(e)}