import json
import base64

def lambda_handler(event, context):
    print(f"Recibidos {len(event['Records'])} registros de Kinesis.")
    
    processed_records = []
    
    for record in event['Records']:
        # 1. Decodificar el dato de Base64 a String y luego a Diccionario
        payload = base64.b64decode(record['kinesis']['data']).decode('utf-8')
        transaction = json.loads(payload)
        
        # 2. Lógica de "Primer Nivel": Alerta de monto alto
        # Si la transacción supera los $4,000, la marcamos como sospechosa de inmediato
        if transaction['amount'] > 4000:
            print(f"⚠️ ALERTA: Transacción sospechosa detectada: {transaction['transaction_id']} por ${transaction['amount']}")
            transaction['high_value_alert'] = True
        else:
            transaction['high_value_alert'] = False
            
        processed_records.append(transaction)
        
    # Por ahora, solo imprimimos el resultado. 
    # En la siguiente fase, estos datos irán a Databricks o DynamoDB.
    return {
        'statusCode': 200,
        'body': json.dumps(f"Procesados {len(processed_records)} registros.")
    }