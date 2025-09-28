# 🪣 Task 1: S3 Setup and File Uploads (Assignment 2)

In this task, we prepare an S3 bucket that will be automatically cleaned up by a Lambda function.

---

## ✅ Step-by-Step Instructions

### 1. Create a New S3 Bucket

- Navigate to: [AWS S3 Console](https://s3.console.aws.amazon.com/s3)
- Click on **Create bucket**
- Choose:
  - **Bucket name:** `auto-cleanup-demo-bucket` (or any unique name)
  - **Region:** Your preferred AWS region
- Leave default settings unless you need to change encryption or access settings
- Click **Create bucket**

---

### 2. Upload Files

- Upload at least **5–10 files** to your S3 bucket.
- Try to use files with:
  - Different file types (.txt, .log, .json, etc.)
  - Different timestamps (some older than 30 days if possible)

💡 To simulate "old files":
- Use an older machine file (or)
- Temporarily change your system time and upload the file

---

### 3. File Structure (Example)

```
auto-cleanup-demo-bucket/
├── report_2022_01.txt
├── temp_2022_12.log
├── notes_recent.txt
├── archive/old_logs.json
```

---

### 4. Final Check

- Go to your bucket → Select "Objects"
- Confirm you have a mix of files with various `LastModified` timestamps

📸 **Take Screenshot:**
- S3 bucket object list with file names and "Last modified" column

---

✅ Once the files are uploaded, proceed to IAM role creation for Lambda.