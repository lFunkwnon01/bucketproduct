import boto3
import json
import base64

def lambda_handler(event, context):
    # Parsear body
    body = event['body']
    if isinstance(body, str):
        body = json.loads(body)

    # Entrada
    nombre_bucket = body['bucket']
    directorio = body['directorio']
    nombre_archivo = body['nombre_archivo']
    contenido_base64 = body['archivo_base64']

    # Decodificar el archivo de base64
    contenido = base64.b64decode(contenido_base64)

    # Proceso - subir al path: directorio/nombre_archivo
    s3 = boto3.client('s3')
    s3.put_object(
        Bucket=nombre_bucket,
        Key=f"{directorio}/{nombre_archivo}",
        Body=contenido
    )

    # Salida
    return {
        'statusCode': 200,
        'mensaje': f'Archivo {nombre_archivo} subido correctamente a {nombre_bucket}/{directorio}/'
    }