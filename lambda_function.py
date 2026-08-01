import json
import boto3

s3 = boto3.client("s3")
bedrock = boto3.client("bedrock-runtime")

MODEL_ID = "amazon.nova-lite-v1:0"

def lambda_handler(event, context):

    print(json.dumps(event))

    bucket = event["Records"][0]["s3"]["bucket"]["name"]
    key = event["Records"][0]["s3"]["object"]["key"]

    response = s3.head_object(
        Bucket=bucket,
        Key=key
    )

    metadata = {
        "File Name": key,
        "File Size": response["ContentLength"],
        "Content Type": response["ContentType"]
    }

    prompt = f"""
You are an AI assistant.

Based on the following image metadata, suggest ONE clean descriptive filename.

Metadata:

{metadata}

Return only the filename.
"""

    body = {
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = bedrock.invoke_model(
        modelId=MODEL_ID,
        body=json.dumps(body),
        contentType="application/json"
    )

    result = json.loads(
        response["body"].read()
    )

    print(result)

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }
