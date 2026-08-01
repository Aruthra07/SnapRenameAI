# Project Flow

1. User uploads an image to Amazon S3.
2. Amazon S3 generates an ObjectCreated event.
3. AWS Lambda is automatically invoked.
4. Lambda reads the uploaded image information.
5. Lambda sends a prompt to Amazon Bedrock Nova Lite.
6. Bedrock generates a smart filename suggestion.
7. The generated filename is logged to Amazon CloudWatch.
