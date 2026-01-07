import boto3
import json
import time
import random
import uuid
from datetime import datetime
from faker import Faker

# Configuración
fake = Faker()
STREAM_NAME = 'transactions-stream'
REGION = 'us-east-2' # Cambia según tu región

# Inicializar cliente de Kinesis
kinesis_client = boto3.client('kinesis', region_name=REGION)

def generate_transaction():
    """Genera una transacción sintética con potencial de fraude"""
    return {
        'transaction_id': str(uuid.uuid4()),
        'user_id': f"user_{random.randint(1, 100)}",
        'amount': round(random.uniform(10.0, 5000.0), 2),
        'merchant': random.choice(['Amazon', 'Netflix', 'Walmart', 'Apple', 'Unknown_Merchant']),
        'location': fake.city(),
        'timestamp': datetime.utcnow().isoformat()
    }

def send_to_kinesis():
    print(f"Iniciando envío de datos a {STREAM_NAME}...")
    try:
        while True:
            data = generate_transaction()
            
            # Enviar a Kinesis
            response = kinesis_client.put_record(
                StreamName=STREAM_NAME,
                Data=json.dumps(data),
                PartitionKey=data['user_id'] # Importante para ordenamiento por usuario
            )
            
            print(f"Enviado: {data['user_id']} - ${data['amount']} | Seq: {response['SequenceNumber'][:10]}...")
            
            # Esperar entre 0.5 y 2 segundos para simular tráfico real
            time.sleep(random.uniform(0.5, 2))
            
    except KeyboardInterrupt:
        print("\nGenerador detenido por el usuario.")

if __name__ == "__main__":
    send_to_kinesis()