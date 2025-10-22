# database.py
from motor.motor_asyncio import AsyncIOMotorClient

# Detalles de conexión
MONGO_DETAILS = "mongodb+srv://pdanielvazquez_db_user:PZBgXtcZ0xL0nUL5@cluster0.y1x7qsj.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0" # o la URI de MongoDB Atlas

# Conexión al cliente
client = AsyncIOMotorClient(MONGO_DETAILS)

# Selección de la base de datos
database = client.my_database

# Selección de la colección
student_collection = database.get_collection("students")
