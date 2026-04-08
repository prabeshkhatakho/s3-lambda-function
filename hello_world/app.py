import json
import boto3
import base64
import os
import uuid

# Initialize S3 client
s3 = boto3.client('s3')
BUCKET_NAME = os.environ.get('BUCKET_NAME')

def lambda_handler(event, context):
    try:
        # API Gateway sends binary data as a base64 string
        if event.get('isBase64Encoded'):
            file_content = base64.b64decode(event['body'])
        else:
            file_content = event['body'].encode('utf-8')

        # Generate a unique name for the image
        file_name = f"image_{uuid.uuid4()}.jpg"

        # Upload to S3
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=file_name,
            Body=file_content,
            ContentType='image/jpeg'
        )

        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Upload Success!", "s3_key": file_name})
        }
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}
