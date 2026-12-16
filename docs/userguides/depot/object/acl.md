---
tags:
  - Data Depot
  - Object Storage
authors:
  - hkashgar
search:
  boost: 2
draft: false
---

[Back to Depot Object Storage](index.md)

# Credentials and Access Control

## Getting Your Keys

The `mykeys` tool retrieves your S3 credentials for the Depot Object Store. It fetches your access key and secret key from the RCAC S3 key service.

!!! note "Prerequisites"
    Your research group must have [Depot Object space](access.md#getting-space), and you must be a member of that group, before you can retrieve credentials.

### Usage

`mykeys` is available on the following systems:

- Negishi, Gilbreth, and Gautschi login nodes
- The Data Depot server, `data.rcac.purdue.edu`

If you use one of these clusters, log in to one of its login nodes and run:

```bash
mykeys
```

If you do not have access to Negishi, Gilbreth, or Gautschi, run `mykeys` on the Data Depot server instead. Replace `myusername` with your Purdue career account username:

```bash
ssh myusername@data.rcac.purdue.edu mykeys
```

### Example Output

```
=====================================
  S3 Credentials for: username
=====================================
Access Key : YOUR_ACCESS_KEY_HERE
Secret Key : YOUR_SECRET_KEY_HERE
=====================================
```

Use these credentials with S3-compatible tools such as `rclone`, `s3cmd`, or Python `boto3`. See [User Tools](usertools.md).

## Keeping Credentials Safe

- **Never commit keys** to Git repositories, notebooks, or container images.
- **Prefer environment variables or config files** with restricted permissions (for example, `chmod 600 ~/.s3cfg`) over hardcoding keys in scripts.
- If you believe your secret key has been exposed, [contact us](https://www.rcac.purdue.edu/help) right away so the key can be replaced.

## Sharing Buckets

Buckets in the Depot Object Store can be shared with other users, applications, and workflows. To grant another person or service access to one of your group's buckets, or to change the level of access (read-only or read-write), [contact us](https://www.rcac.purdue.edu/help) with the bucket name and who needs access.
