import boto3
import json

def lambda_handler(event, context):
    # Parsear body
    body = event['body']
    if isinstance(body, str):
        body = json.loads(body)

    # Entrada
    nombre_bucket = body['bucket']
    nombre_directorio = body['directorio']

    # Proceso - en S3 un directorio es un objeto vacío que termina en /
    s3 = boto3.client('s3')
    s3.put_object(
        Bucket=nombre_bucket,
        Key=f"{nombre_directorio}/"
    )

    # Salida
    return {
        'statusCode': 200,
        'mensaje': f'Directorio {nombre_directorio} creado en bucket {nombre_bucket}'
    }