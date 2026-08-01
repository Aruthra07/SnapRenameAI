# SnapRenameAI01
Project Overview
Features
AWS Services
Architecture
Deployment Guide
Screenshots
Future Improvements
Author Information
<p align="center">
  <img src="cover.png.png" width="900">
</p>
<div align="center">

# 📸 SnapRenameAI

### 🤖 AI-Powered Intelligent Image Filename Generator using AWS Serverless & Amazon Bedrock

<p align="center">
  <img src="assets/project_deploy.png" width="100%">
</p>

![AWS](https://img.shields.io/badge/AWS-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)
![Amazon Bedrock](https://img.shields.io/badge/Amazon%20Bedrock-232F3E?style=for-the-badge)
![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge)
![Amazon S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=for-the-badge)
![API Gateway](https://img.shields.io/badge/API%20Gateway-EA4335?style=for-the-badge)
![AWS Amplify](https://img.shields.io/badge/AWS%20Amplify-FF9900?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge)

### 🚀 AWS Builder Weekend Annoying Task Challenge 2026 Submission

*Automating one of the most repetitive digital tasks using AWS Serverless Technologies and Generative AI.*

</div>

---

# 📖 Overview

Every day we upload hundreds of screenshots, photos, scanned documents, and project assets to cloud storage. Unfortunately, these files often receive generic names such as:

```text
IMG_001.jpg
Screenshot (15).png
Photo_20260731.jpeg
```

These filenames make searching and organizing files difficult over time.

**SnapRenameAI** solves this problem by automatically generating meaningful filename suggestions whenever an image is uploaded.

Using Amazon Bedrock and AWS Serverless technologies, the application intelligently processes uploaded images and generates descriptive filenames, reducing manual effort and improving digital organization.

---

# 🎯 Problem Statement

Managing image files manually becomes increasingly difficult as the number of uploads grows.

Traditional filenames:

❌ IMG_001.jpg

❌ DSC_0123.jpeg

❌ Screenshot_145.png

provide no information about the image content.

Users must manually rename files every single time.

This repetitive process wastes time and reduces productivity.

---

# 💡 Solution

SnapRenameAI introduces an AI-powered workflow that automatically suggests meaningful filenames for uploaded images.

Instead of manually organizing files, users simply upload an image.

The AWS Serverless architecture automatically processes the upload and generates an intelligent filename suggestion using Amazon Bedrock.

---

# ✨ Key Features

- 🤖 AI-Powered Filename Suggestions
- ☁ Fully Serverless Architecture
- 📦 Amazon S3 Storage
- ⚡ AWS Lambda Processing
- 🧠 Amazon Bedrock (Nova Lite)
- 🌐 API Gateway Integration
- 📊 CloudWatch Monitoring
- 🔐 IAM Security
- 🚀 AWS Amplify Frontend Ready
- 📈 Easily Scalable
- 💰 AWS Free Tier Friendly

---

# 🌟 Why SnapRenameAI?

✔ Eliminates repetitive manual file renaming

✔ Demonstrates Generative AI integration

✔ Uses event-driven serverless architecture

✔ Built entirely using AWS managed services

✔ Easily extendable into a production application

---

# 🛠 Technology Stack

| Category | Technology |
|------------|------------|
| Language | Python |
| Cloud Platform | Amazon Web Services |
| Storage | Amazon S3 |
| Compute | AWS Lambda |
| AI | Amazon Bedrock (Nova Lite) |
| Monitoring | Amazon CloudWatch |
| Security | AWS IAM |
| API | Amazon API Gateway |
| Frontend | AWS Amplify |
| Version Control | GitHub |
# 🏗️ System Architecture

SnapRenameAI follows an **event-driven serverless architecture** built entirely on AWS managed services.

```text
                           ┌─────────────────────┐
                           │      User Uploads   │
                           │       an Image      │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │     Amazon S3       │
                           │  Image Storage      │
                           └──────────┬──────────┘
                                      │
                         ObjectCreated Event
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │    AWS Lambda       │
                           │ Image Processing    │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ Amazon Bedrock      │
                           │  Nova Lite Model    │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ AI Filename         │
                           │ Suggestion          │
                           └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ Amazon CloudWatch   │
                           │ Monitoring & Logs   │
                           └─────────────────────┘
```

---

# 🔄 End-to-End Workflow

The application performs the following sequence automatically:

### 📤 Step 1 — Upload Image

The user uploads an image into the configured Amazon S3 bucket.

↓

### 📦 Step 2 — Amazon S3 Event

Amazon S3 detects a new object and immediately generates an **ObjectCreated** event.

↓

### ⚡ Step 3 — AWS Lambda Invocation

The ObjectCreated event automatically triggers the Lambda function.

↓

### 📊 Step 4 — Read Object Metadata

Lambda retrieves information such as:

- File Name
- File Size
- Content Type

↓

### 🧠 Step 5 — Amazon Bedrock Processing

Lambda sends the metadata as a prompt to **Amazon Bedrock Nova Lite** requesting an intelligent filename suggestion.

↓

### 🤖 Step 6 — AI Suggestion

Amazon Bedrock returns a descriptive filename.

Example:

```text
Original File

IMG_0001245.jpeg

↓

AI Suggestion

flower_image.jpeg
```

↓

### 📈 Step 7 — CloudWatch Logging

The generated response is logged inside Amazon CloudWatch for monitoring and debugging.

---

# ☁ AWS Services Used

| AWS Service | Purpose |
|-------------|---------|
| Amazon S3 | Stores uploaded images |
| AWS Lambda | Executes Python code automatically |
| Amazon Bedrock | Generates AI-powered filename suggestions |
| Amazon CloudWatch | Monitors Lambda execution |
| AWS IAM | Manages secure permissions |
| Amazon API Gateway | Provides REST endpoint for future frontend integration |
| AWS Amplify | Hosts the frontend application |

---

# 📁 Project Structure

```text
SnapRenameAI01/

│

├── README.md

├── LICENSE

├── requirements.txt

├── lambda_function.py

│

├── frontend/

│   ├── index.html

│   ├── style.css

│   └── script.js

│

├── assets/

│   ├── bucket.png

│   ├── function.png

│   ├── trigger.png

│   ├── role.png

│   ├── cloudwatch.png

│   ├── cloudwatchlog_stream.png

│   ├── api_integration.png

│   ├── deployment_proof.png

│   ├── file_rename_demo.png

│   ├── project_deploy.png

│   └── renamed_files_proof.png

│

└── docs/
```

---

# 📂 Repository Highlights

### 📄 lambda_function.py

Contains the serverless backend logic responsible for:

- Reading S3 events
- Collecting image metadata
- Invoking Amazon Bedrock
- Returning AI-generated filename suggestions

---

### 📄 requirements.txt

Lists project dependencies required for local development.

Current dependency:

```text
boto3
```

---

### 📄 frontend/

Contains the static web interface hosted through AWS Amplify.

Includes:

- HTML
- CSS
- JavaScript

---

### 📄 assets/

Contains all screenshots demonstrating the complete AWS workflow.

These screenshots provide evidence of:

- Successful deployment
- Working Lambda function
- S3 integration
- API Gateway
- CloudWatch execution
- AI filename generation

---

# 🔐 Security

SnapRenameAI follows AWS security best practices.

The Lambda execution role is configured with permissions to access:

- Amazon S3
- Amazon Bedrock Runtime
- Amazon CloudWatch Logs

using AWS IAM policies.

No AWS credentials are stored inside the application source code.

Sensitive resources remain protected through IAM role-based authentication.

---# 📸 Project Demonstration

This section provides a visual walkthrough of the complete development and deployment process of **SnapRenameAI**. Each screenshot highlights an important stage of the application, demonstrating how different AWS services work together to automate intelligent filename generation.

---

# 🚀 Deployment Overview

![Project Deployment](assets/project_deploy.png)

The project was successfully deployed using a fully serverless AWS architecture.

### Deployment Highlights

- AWS Lambda configured using Python
- Amazon S3 configured as the event source
- Amazon Bedrock integrated for AI inference
- Amazon CloudWatch enabled for monitoring
- IAM Role configured with least-privilege permissions
- API Gateway prepared for frontend communication
- AWS Amplify configured for web hosting

This demonstrates a complete cloud-native deployment using managed AWS services.

---

# ☁ Amazon S3 Bucket

![Amazon S3 Bucket] <img width="1920" height="1080" alt="bucket" src="https://github.com/user-attachments/assets/48565040-12aa-46b3-872f-070937e8a379" />


Amazon S3 serves as the application's storage layer.

Whenever a user uploads an image:

- The image is securely stored.
- Amazon S3 automatically generates an **ObjectCreated** event.
- That event immediately invokes the Lambda function.

This event-driven architecture removes the need for polling or manual execution.

---

# ⚡ AWS Lambda Function

![Lambda Function]<img width="1898" height="877" alt="function" src="https://github.com/user-attachments/assets/9408fd12-f5cc-4358-8ea3-a33a23a9dceb" />



AWS Lambda contains the core business logic of SnapRenameAI.

The Lambda function performs the following operations:

- Receives S3 ObjectCreated events.
- Reads uploaded object information.
- Retrieves metadata from Amazon S3.
- Creates an AI prompt.
- Invokes Amazon Bedrock.
- Returns an intelligent filename suggestion.
- Logs the complete execution to CloudWatch.

Because Lambda is serverless, there is no infrastructure to manage.

---

# 🔄 S3 Trigger Configuration

![Lambda Trigger]


This screenshot shows the automatic integration between Amazon S3 and AWS Lambda.

Whenever an image is uploaded:

```
Upload Image

↓

Amazon S3

↓

ObjectCreated Event

↓

Lambda Execution
```

No user interaction is required after the upload.

---

# 🔐 IAM Execution Role

![IAM Role](assets/role.png)

AWS Identity and Access Management (IAM) controls access between AWS services.

The Lambda execution role grants permission to:

- Read uploaded images from Amazon S3
- Invoke Amazon Bedrock
- Write logs to Amazon CloudWatch

Using IAM roles keeps credentials secure and follows AWS security best practices.

---

# 🌐 API Gateway Integration

![API Gateway]<img width="916" height="775" alt="deployment_proof" src="https://github.com/user-attachments/assets/c9597181-4934-434e-8072-0cfd381fcd06" />


Amazon API Gateway was configured to expose the backend through an HTTP endpoint.

This prepares the project for future enhancements where users can upload images directly from a web application instead of interacting with Amazon S3.

Although the current implementation primarily uses S3 Event Notifications, API Gateway makes the architecture extensible for real-time applications.

---

# 📊 CloudWatch Monitoring

![CloudWatch]<img width="865" height="802" alt="cloudwatchlog_stream" src="https://github.com/user-attachments/assets/04447134-82e7-4cfc-b7dc-78b522054767" />


Amazon CloudWatch provides complete visibility into application execution.

Each Lambda invocation records:

- Invocation time
- Execution duration
- Request details
- Bedrock response
- Error messages (if any)

CloudWatch was invaluable during development for debugging and validating application behavior.

---

# 📜 CloudWatch Log Stream

![CloudWatch Log Stream](assets/cloudwatchlog_stream.png)

The log stream captures detailed runtime information generated by the Lambda function.

These logs confirmed that:

- The S3 trigger fired successfully.
- Lambda executed without errors.
- Amazon Bedrock returned an AI-generated response.
- The serverless workflow completed successfully.

This provided confidence that every AWS component was functioning correctly.

---

# 🤖 AI Filename Suggestion

![Filename Suggestion](assets/file_rename_demo.png)

Once Amazon Bedrock receives the prompt, it generates a descriptive filename suggestion.

Example workflow:

```
Input

IMG_001245.jpg

↓

Amazon Bedrock

↓

flower_image.jpeg
```

This demonstrates how Generative AI can simplify repetitive file organization tasks.

---

# ✅ Deployment Verification

![Deployment Verification]<img width="796" height="612" alt="file_rename" src="https://github.com/user-attachments/assets/f25e727d-bf9f-4500-a4d3-1938c55caa30" />


This screenshot confirms that the AWS resources have been successfully configured and deployed.

Deployment verification includes:

- Lambda deployment
- API Gateway configuration
- Bedrock integration
- IAM permissions
- Amazon S3 trigger
- CloudWatch monitoring

---

# 🎉 Final Output

![Generated Filename]<img width="1695" height="435" alt="renamed_files proof" src="https://github.com/user-attachments/assets/47f5ea0b-08df-4023-a4ea-d85cd2cf23f9" />


The application successfully processes uploaded images through the complete serverless workflow and generates AI-powered filename suggestions.

This demonstrates the successful integration of:

- Amazon S3
- AWS Lambda
- Amazon Bedrock
- CloudWatch
- IAM
- API Gateway

into one unified cloud-native application.

---

# 📈 Project Outcomes

By completing this project I gained practical experience with:

✅ AWS Serverless Architecture

✅ Event-Driven Computing

✅ Amazon Bedrock

✅ Generative AI Integration

✅ AWS Lambda

✅ Amazon S3

✅ CloudWatch Monitoring

✅ IAM Security

✅ API Gateway

✅ AWS Amplify

More importantly, this project showed how a small, everyday annoyance can be solved using modern cloud technologies and AI.
# 🚀 Getting Started

Follow these steps to deploy **SnapRenameAI** in your own AWS account.

---

## Prerequisites

Before deploying the project, ensure you have:

- AWS Account
- Amazon Bedrock Model Access (Nova Lite)
- AWS CLI (Optional)
- Python 3.12+
- Git
- GitHub Account

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/Aruthra07/SnapRenameAI01.git
```

Move into the project directory

```bash
cd SnapRenameAI01
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ⚙ AWS Configuration

## Step 1 — Create Amazon S3 Bucket

Create a bucket that will store uploaded images.

Example:

```
snaprenameai-images
```

Enable:

- ObjectCreated Events

---

## Step 2 — Create AWS Lambda Function

Runtime

```
Python 3.12
```

Upload

```
lambda_function.py
```

Deploy the function.

---

## Step 3 — Configure IAM Role

Attach the following permissions:

- AmazonS3FullAccess
- AmazonBedrockFullAccess
- AWSLambdaBasicExecutionRole

---

## Step 4 — Enable Amazon Bedrock

Request access to:

```
Amazon Nova Lite
```

inside

Amazon Bedrock → Model Access

---

## Step 5 — Configure Trigger

Inside Lambda

```
Add Trigger

↓

Amazon S3

↓

ObjectCreated
```

Select your bucket.

---

## Step 6 — Test the Workflow

Upload any image into the configured Amazon S3 bucket.

The complete workflow executes automatically.

```
Image Upload

↓

Amazon S3

↓

Lambda

↓

Amazon Bedrock

↓

CloudWatch
```

---

# 🧠 Lambda Workflow

The Lambda function performs the following operations:

1. Receives the S3 ObjectCreated event.
2. Reads uploaded image metadata.
3. Constructs a prompt.
4. Sends the prompt to Amazon Bedrock.
5. Receives the AI-generated filename suggestion.
6. Logs the response to CloudWatch.
7. Returns the execution result.

---

# 📊 Project Highlights

✔ Fully Serverless

✔ Event Driven

✔ AI Powered

✔ Cloud Native

✔ AWS Free Tier Friendly

✔ Easy to Extend

✔ Secure IAM Architecture

✔ No Server Management

---

# 📈 Challenges Faced

While developing SnapRenameAI, I encountered several real-world cloud engineering challenges.

### IAM Permissions

Initially, configuring secure permissions between Amazon S3, Lambda, Bedrock, and CloudWatch required careful policy management.

---

### Amazon Bedrock Integration

Learning the Bedrock Runtime API and understanding request/response structures provided valuable hands-on experience with Generative AI services.

---

### Event-Driven Architecture

Connecting Amazon S3 Event Notifications with Lambda highlighted the power of serverless automation while also requiring careful trigger configuration.

---

### Debugging

Amazon CloudWatch Logs became the primary tool for identifying issues, validating execution flow, and monitoring successful AI responses.

---

# 🎓 Key Learnings

Through this project I gained practical experience in:

- AWS Lambda
- Amazon S3
- Amazon Bedrock
- Amazon API Gateway
- AWS Amplify
- CloudWatch
- IAM
- Event-Driven Architecture
- Generative AI
- Serverless Computing

This project significantly strengthened my understanding of modern cloud-native application development.

---

# 🚀 Future Enhancements

Although the current implementation successfully demonstrates AI-powered filename generation, several exciting improvements can be added.

### Planned Enhancements

- Vision-based image understanding
- Automatic object renaming inside S3
- Amazon Rekognition integration
- DynamoDB filename history
- User authentication using Amazon Cognito
- Upload progress indicator
- Drag-and-drop web interface
- Multi-language filename generation
- Mobile responsive frontend
- AI image caption generation
- Metadata enrichment
- Batch image processing

---

# 🏆 AWS Builder Challenge

This project was developed as part of the

## AWS Builder Weekend Annoying Task Challenge 2026

The challenge encouraged builders to automate one repetitive task using AWS services.

SnapRenameAI demonstrates how Generative AI and Serverless Computing can work together to eliminate repetitive file management tasks.

---

# 👨‍💻 Author

## Aruthra S M

**Bachelor of Engineering (Electronics and Communication Engineering)**

SNS College of Engineering

Cloud Computing • Artificial Intelligence • AWS • IoT • Automation

### Connect with me

GitHub

https://github.com/Aruthra07

Project Repository

https://github.com/Aruthra07/SnapRenameAI01

LinkedIn

(Add your LinkedIn URL)

---

# 🤝 Contributing

Contributions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Submit a Pull Request.

Suggestions and improvements are always appreciated.

---

# ⭐ Support

If you found this project helpful,

please consider giving it a ⭐

Your support motivates future improvements and open-source contributions.

---

# 📄 License

This project is licensed under the **MIT License**.

See the LICENSE file for more information.

---

<div align="center">

## 🚀 Built with AWS Serverless Technologies & Amazon Bedrock

**Made with ❤️ by Aruthra S M**

⭐ Thank you for visiting SnapRenameAI ⭐

</div>
