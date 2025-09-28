import boto3
from datetime import datetime, timezone, timedelta

def lambda_handler(event, context):
    # Set your bucket name here
    bucket_name = 'auto-cleanup-demo-bucket'
    days_threshold = 30

    s3 = boto3.client('s3')
    deleted_files = []

    # Calculate cutoff date
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_threshold)

    # List all objects in the bucket
    response = s3.list_objects_v2(Bucket=bucket_name)

    if 'Contents' in response:
        for obj in response['Contents']:
            key = obj['Key']
            last_modified = obj['LastModified']

            if last_modified < cutoff_date:
                print(f"Deleting: {key} | Last Modified: {last_modified}")
                s3.delete_object(Bucket=bucket_name, Key=key)
                deleted_files.append(key)
            else:
                print(f"Keeping: {key} | Last Modified: {last_modified}")
    else:
        print("No objects found in the bucket.")

    return {
        'DeletedFiles': deleted_files,
        'Count': len(deleted_files)
    }