# S3_Lambda_Automations-clean-S3

## 🪣 Automated S3 Bucket Cleanup using AWS Lambda & Boto3

This project demonstrates how to automatically delete files older than 30 days from an Amazon S3 bucket using an AWS Lambda function and Boto3 (AWS SDK for Python).

---

## 📁 Project Structure

```
Assignment_2_S3_Cleanup/
├── 01_s3_setup/             # Instructions to create bucket and upload files
├── 02_iam_role/             # IAM role setup with S3 permissions
├── 03_lambda_function/      # Python Lambda code using Boto3
├── 04_documentation/        # Final README.md
```

---

## ✅ Tasks Overview

### Task 1: S3 Bucket Setup

- Create a new S3 bucket (e.g., `auto-cleanup-demo-bucket`)
- Upload multiple files with different last modified dates
- Use old files (or manipulate timestamps) to simulate files older than 30 days

---

### Task 2: IAM Role for Lambda

- Create IAM role: `LambdaS3CleanupRole`
- Attach policy: `AmazonS3FullAccess`
- Alternatively, use custom policy with:
  - `s3:ListBucket`
  - `s3:GetObject`
  - `s3:DeleteObject`
  - Scope it to a specific bucket using ARN

---

### Task 3: Lambda Function (Python + Boto3)

- Use runtime: Python 3.x
- Assign the IAM role above
- Deploy script: `s3_cleanup_lambda.py`

The Lambda function:
- Scans the specified S3 bucket
- Deletes files older than 30 days
- Logs file names that are deleted

---

### Task 4: Manual Invocation

- Go to Lambda Console → Your Function → Click **Test**
- Configure test event (default template is fine)
- Invoke the function
- Go to S3 Console → Check that only recent files remain

---

## 🧪 Validation Steps

- Ensure Lambda ran successfully
- Validate that files older than 30 days were removed
- Confirm recent files are still present

---
