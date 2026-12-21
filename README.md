# 🌍 Secure Serverless IP Geolocation & Log Enrichment Pipeline Using AWS

### 🚀 AWS Lambda | Amazon S3 | AWS Secrets Manager | IAM | Python | Boto3 | REST API

## 📌 Project Overview

This project demonstrates the design and implementation of a **secure, event-driven serverless data processing pipeline using AWS**.

The solution automatically processes JSON-based application access logs uploaded to an Amazon S3 bucket, extracts IP addresses, retrieves geographical information using the **IPGeolocation API**, and stores the enriched JSON files in a separate destination bucket.

The architecture focuses on **automation, security, and least-privilege access control**, ensuring that sensitive API credentials are securely managed and AWS resources are accessed through custom IAM policies.

### 🎯 Key Objectives

- ✅ **Automate log enrichment** using AWS Lambda and Amazon S3.
- ✅ **Eliminate manual intervention** through event-driven processing.
- ✅ **Secure API credentials** using AWS Secrets Manager.
- ✅ **Implement least-privilege access** using custom IAM policies.
- ✅ **Avoid hardcoded AWS credentials and API tokens** in application code.
- ✅ **Separate source and processed data** using dedicated S3 buckets.
- ✅ **Enable execution logging** using Amazon CloudWatch.
- ✅ **Integrate AWS services with external REST APIs** using Python.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| **AWS Lambda** | Serverless Python execution |
| **Amazon S3** | Source and destination file storage |
| **AWS Secrets Manager** | Secure API token storage |
| **AWS IAM** | Custom access control policies |
| **Amazon CloudWatch** | Lambda execution logging |
| **Python 3** | Application development |
| **Boto3** | AWS SDK for Python |
| **Requests** | REST API communication |
| **IPGeolocation API** | IP address geolocation lookup |
| **JSON** | Input and output data format |

**AWS Region:** `ap-south-1` (Mumbai)

---

## 🏗️ Architecture & Workflow

The solution follows an **event-driven serverless architecture**.

### Architecture Diagram

```text
          JSON File Upload
                  |
                  v
       +----------------------+
       | Amazon S3            |
       | Source Bucket        |
       +----------------------+
                  |
                  | ObjectCreated Event
                  v
       +----------------------+
       | AWS Lambda           |
       | Python Function      |
       +----------------------+
                  |
          +-------+--------+
          |                |
          v                v
 +----------------+  +------------------+
 | AWS Secrets    |  | Amazon S3        |
 | Manager        |  | Download JSON    |
 +----------------+  +------------------+
          |                |
          | API Token      | IP Address
          |                |
          +-------+--------+
                  |
                  v
       +----------------------+
       | IPGeolocation API    |
       | Country Lookup       |
       +----------------------+
                  |
                  | Country Name
                  v
       +----------------------+
       | AWS Lambda           |
       | JSON Enrichment      |
       +----------------------+
                  |
                  | Processed JSON
                  v
       +----------------------+
       | Amazon S3            |
       | Destination Bucket   |
       +----------------------+

       AWS IAM
          |
          +-- S3 Permissions
          +-- Secrets Manager Access
          +-- CloudWatch Logs Access

       Amazon CloudWatch
          |
          +-- Lambda Execution Logs
```

---

## ⚙️ How It Works

### Step 1: JSON File Upload

A JSON file containing application request information is uploaded to the **Amazon S3 source bucket**.

**Source Bucket:**

`src.hazeljuan.online`

### Step 2: Event-Driven Lambda Invocation

Amazon S3 generates an **ObjectCreated event** when a new JSON file is uploaded.

This event automatically invokes the configured **AWS Lambda function**.

No manual intervention is required.

### Step 3: Download and Parse JSON

The Lambda function:

1. Identifies the uploaded S3 object.
2. Downloads the JSON file.
3. Parses the JSON content.
4. Extracts the IP address.

### Step 4: Secure API Token Retrieval

The Lambda function retrieves the IPGeolocation API token from **AWS Secrets Manager**.

The API token is **not hardcoded in the Python application**.

### Step 5: IP Geolocation Lookup

The Lambda function sends an HTTPS request to the IPGeolocation API.

The API returns geographical information associated with the supplied IP address.

### Step 6: JSON Data Enrichment

The Lambda function adds a new field named **`Country`** to the original JSON data.

All existing JSON fields are preserved.

### Step 7: Upload Processed File

The enriched JSON file is uploaded to the destination S3 bucket.

**Destination Bucket:**

`destination.hazeljuan.online`

### Step 8: Execution Logging

Amazon CloudWatch provides Lambda execution logs for monitoring and troubleshooting.

---

# 📥 Input and Output Demonstration

## 1️⃣ Original JSON File

**Filename:** `44.210.98.31.json`

The input represents an application access log containing:

- Client IP address
- HTTP User-Agent
- HTTP response status
- Requested API endpoint

### Input JSON

```json
{
  "ip": "44.210.98.31",
  "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
  "Status": 200,
  "Path": "/api/v1/profile"
}
```

**Source Location:**

`S3 → src.hazeljuan.online → 44.210.98.31.json`

---

## 2️⃣ Lambda Processing

Once the JSON file is uploaded, the Lambda function automatically executes.

The IP address is extracted using:

```python
remoteIp = data['ip']
```

**Extracted IP Address:**

`44.210.98.31`

The Lambda function retrieves the API token from AWS Secrets Manager and queries the IPGeolocation API.

**Country Identified:**

`United States`

The returned country is inserted into the JSON:

```python
data['Country'] = country
```

---

## 3️⃣ Enriched JSON Output

After successful processing, the destination bucket receives the updated JSON file.

**Output Filename:** `44.210.98.31.json`

### Output JSON

```json
{
  "ip": "44.210.98.31",
  "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
  "Status": 200,
  "Path": "/api/v1/profile",
  "Country": "United States"
}
```

**Destination Location:**

`S3 → destination.hazeljuan.online → 44.210.98.31.json`

### ✅ Processing Results

- Original JSON fields are preserved.
- The IP address is successfully extracted.
- The country is identified through the external API.
- A new `Country` field is added.
- The enriched JSON file is uploaded to the destination bucket.
- No manual processing is required.

---

# 🔐 Security Implementation

**Security is one of the primary focuses of this project.**

Rather than granting unrestricted permissions or embedding credentials in application code, the implementation uses AWS-native security services and access-control mechanisms.

## 1. Secure API Credential Management

### AWS Secrets Manager

The IPGeolocation API requires an authentication token.

Instead of hardcoding this credential inside the Lambda function, the API token is securely stored in **AWS Secrets Manager**.

**Secret Name:** `ipgeolocation`

The secret contains an `api_token` field.

### Python Implementation

```python
def get_token():
    smclient = boto3.client(
        'secretsmanager',
        region_name=aws_region
    )

    response = smclient.get_secret_value(
        SecretId=secret_name
    )

    secret = json.loads(response["SecretString"])

    return secret['api_token']
```

### 🔒 Security Benefits

- ✅ No API credentials hardcoded in source code.
- ✅ Sensitive credentials managed separately from application logic.
- ✅ Secret access controlled using AWS IAM.
- ✅ API tokens are not committed to GitHub.
- ✅ Credentials are retrieved dynamically during execution.

---

## 2. Principle of Least Privilege (PoLP)

**Custom IAM policies** are used to control the permissions granted to the Lambda function.

Instead of unrestricted administrative privileges, the Lambda execution role receives permissions for the AWS resources required by the application.

### Source Bucket Access

**Allowed Actions:**

```json
[
  "s3:GetObject",
  "s3:ListBucket"
]
```

**Resources:**

```text
arn:aws:s3:::src.hazeljuan.online
arn:aws:s3:::src.hazeljuan.online/*
```

**Purpose:**

The Lambda function can retrieve files from the source bucket but cannot modify or delete the original data.

### Destination Bucket Access

**Allowed Actions:**

```json
[
  "s3:GetObject",
  "s3:PutObject",
  "s3:ListBucket"
]
```

**Resources:**

```text
arn:aws:s3:::destination.hazeljuan.online
arn:aws:s3:::destination.hazeljuan.online/*
```

**Purpose:**

The Lambda function can retrieve and upload processed JSON files.

Object deletion permissions are not granted.

**Security Note:** These are the configured permissions. Further reduction of unnecessary read and list permissions is a potential improvement.

---

## 3. Restricted Secrets Manager Access

A dedicated IAM policy grants the Lambda function permission to retrieve the required API secret.

**Allowed Action:**

```json
{
  "Action": [
    "secretsmanager:GetSecretValue"
  ]
}
```

**Resource Scope:**

The specific IAM ARN associated with the `ipgeolocation` secret.

### Security Benefits

- Prevents unrestricted access to unrelated secrets.
- Limits permissions to the required secret.
- Separates credential management from application execution.
- Supports secure third-party API integration.

---

## 4. IAM Role-Based AWS Authentication

The Lambda function communicates with AWS services using Boto3.

```python
s3Client = boto3.client(
    's3',
    region_name=aws_region
)
```

**No AWS Access Key ID or Secret Access Key is hardcoded in the application.**

AWS service authentication is handled using the Lambda execution role.

### Security Benefits

- ✅ No hardcoded AWS credentials.
- ✅ Uses temporary IAM role credentials.
- ✅ Centralized permission management.
- ✅ Eliminates the need for long-lived application credentials.

---

## 5. CloudWatch Logging

Amazon CloudWatch is used for AWS Lambda execution logging.

**IAM Logging Permissions:**

```json
[
  "logs:CreateLogGroup",
  "logs:CreateLogStream",
  "logs:PutLogEvents"
]
```

### Operational Benefits

- Monitoring Lambda execution.
- Troubleshooting processing failures.
- Identifying application errors.
- Reviewing execution logs.

---

# 🐍 AWS Lambda Function

The Lambda function is developed using **Python and Boto3**.

### Libraries Used

| Library | Purpose |
|---------|---------|
| `boto3` | AWS service integration |
| `requests` | External REST API communication |
| `json` | JSON parsing and modification |
---

# 🚀 Key Features

### ✅ Fully Serverless Architecture

Uses AWS Lambda without requiring dedicated application servers.

### ✅ Event-Driven Automation

Automatically processes JSON files using Amazon S3 event notifications.

### ✅ Secure Secrets Management

Uses AWS Secrets Manager instead of hardcoded API credentials.

### ✅ Custom IAM Policies

Implements resource-specific permissions for AWS services.

### ✅ Role-Based Authentication

Uses the Lambda execution role instead of static AWS credentials.

### ✅ Automated JSON Enrichment

Identifies the country associated with an IP address and updates the original JSON.

### ✅ Source and Destination Isolation

Uses separate S3 buckets for incoming and processed files.

### ✅ CloudWatch Integration

Supports Lambda execution monitoring and troubleshooting.

---

# 💼 DevOps Skills Demonstrated

| Domain | Skills |
|--------|--------|
| **AWS Cloud** | Lambda, S3, IAM, Secrets Manager |
| **Cloud Security** | Least privilege, IAM roles, credential management |
| **Automation** | Event-driven processing |
| **Programming** | Python, Boto3 |
| **API Integration** | REST APIs, HTTPS, JSON |
| **Monitoring** | Amazon CloudWatch |
| **Architecture** | Serverless, Event-Driven |
| **Data Processing** | JSON parsing and enrichment |

---

# 🌐 Real-World Use Cases

## 1. Security Log Enrichment

Enrich application access logs with geographical information to provide additional context during security investigations.

## 2. API Traffic Analysis

Analyze the geographical distribution of incoming API requests.

## 3. Centralized Log Processing

Extend the solution to process JSON logs generated by multiple applications.

## 4. Security Monitoring

Use geographical information as additional context when investigating suspicious traffic patterns.

## 5. Automated Data Processing

Apply the same event-driven architecture to other file-processing and data-enrichment workflows.

---


# 🏆 Project Outcomes

Successfully implemented a **serverless IP geolocation processing pipeline** that automatically enriches JSON-based application access logs.

### Key Achievements

- ✅ Designed an event-driven AWS architecture.
- ✅ Automated JSON processing using AWS Lambda.
- ✅ Integrated a third-party geolocation REST API.
- ✅ Implemented API credential storage using AWS Secrets Manager.
- ✅ Created custom IAM policies for controlled AWS resource access.
- ✅ Avoided hardcoding AWS credentials and API tokens.
- ✅ Implemented separate input and output S3 buckets.
- ✅ Integrated CloudWatch execution logging.
- ✅ Developed cloud automation using Python and Boto3.

---

# 📚 References

- https://docs.aws.amazon.com/lambda/
- [Amazon S3 Documentation](https://docs.aws.amazon.com/s3/)
- https://docs.aws.amazon.com/iam/
- https://docs.aws.amazon.com/secretsmanager/
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)

---

## 🎓 Key Learning

This project strengthened my understanding of **AWS serverless architecture, event-driven automation, IAM security, secrets management, and Python-based cloud development**.

It also provided hands-on experience integrating AWS services with external APIs while maintaining a strong focus on **secure credential handling, access control, and cloud automation**.

---

### ⭐ Built with a focus on AWS Cloud Automation, Security, and DevOps Best Practices.
