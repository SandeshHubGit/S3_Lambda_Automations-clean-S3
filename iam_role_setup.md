# 🔐 Task 2: IAM Role for Lambda (S3 Cleanup Function)

In this step, you will create an IAM role that grants your Lambda function the necessary permissions to read and delete S3 objects.

---

## ✅ Step-by-Step Instructions

### 1. Go to IAM Console

- Open: [AWS IAM Dashboard](https://console.aws.amazon.com/iam/)
- Click **Roles** > **Create role**

---

### 2. Choose Trusted Entity

- Select **AWS Service**
- Use Case: **Lambda**
- Click **Next**

---

### 3. Attach Policy

🔹 For simplicity, attach the AWS-managed policy:

```
AmazonS3FullAccess
```

🔒 In production, it's better to use a custom policy with limited scope (see below).

---

### 4. Name and Create Role

- Name: `LambdaS3CleanupRole`
- Description (optional): `Grants Lambda access to delete S3 objects`
- Click **Create Role**

---

### 5. Optional: Least Privilege Policy

Instead of `AmazonS3FullAccess`, you can use this custom inline policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket",
        "s3:DeleteObject",
        "s3:GetObject"
      ],
      "Resource": [
        "arn:aws:s3:::your-bucket-name",
        "arn:aws:s3:::your-bucket-name/*"
      ]
    }
  ]
}
```

➡️ Replace `your-bucket-name` with your actual S3 bucket name.

Attach this using **Add Inline Policy** in IAM Role settings.

---

📸 **Take Screenshot:**
- IAM Role Summary showing `AmazonS3FullAccess` or custom policy

---

✅ Once role is created, proceed to writing the Lambda function using Boto3.