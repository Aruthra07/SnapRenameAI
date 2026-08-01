# SnapRenameAI Architecture

SnapRenameAI follows an event-driven serverless architecture.

```
Image Upload
      │
      ▼
Amazon S3 Bucket
      │
ObjectCreated Event
      ▼
AWS Lambda
      │
      ▼
Amazon Bedrock Nova Lite
      │
      ▼
AI Filename Suggestion
      │
      ▼
Amazon CloudWatch
```

The solution automatically generates meaningful filename suggestions whenever a new image is uploaded to Amazon S3.
