import boto3

# Create S3 client
s3_client = boto3.client('s3')

# List buckets
response = s3_client.list_buckets()

# Print bucket names and creation dates
for bucket in response['Buckets']:
    print("Bucket name:",bucket['Name'] : {bucket['CreationDate']}")