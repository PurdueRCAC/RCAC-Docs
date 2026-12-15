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

# Getting Access and Connecting

## Getting Space

Depot Object space is available to any Purdue research group as a purchase in increments of 1 TB on the [RCAC purchase page](https://www.rcac.purdue.edu/purchase). Participation in the Community Cluster program is not required.

For questions about purchasing or access, [contact us](https://www.rcac.purdue.edu/help).

## Credentials

The Depot Object Store uses S3 access keys, not your Purdue Career Account password. Your credentials consist of two parts:

- **Access Key ID:** a public identifier for your credentials.
- **Secret Access Key:** a private signing key. Keep it confidential, just as you would a password.

Once your space is set up, retrieve your keys with the `mykeys` command. See [Credentials and Access Control](acl.md).

## Connection Parameters

Use this endpoint with any S3-compatible tool or SDK:

```
https://s3.rcac.purdue.edu
```

Address objects with the bucket name in the URL path:

```
https://s3.rcac.purdue.edu/bucket-name/object-key
```

!!! note
    `s3.rcac.purdue.edu` is the endpoint for the Depot Object Store. Anvil Object Storage uses a separate endpoint, `s3.anvil.rcac.purdue.edu`; see [Anvil Object Storage](../../anvil/objectstorage/access.md).

## Network Access

The Depot Object S3 API is accessible from any Purdue network.

<!-- TODO(review): confirm off-campus / cloud-provider access policy for s3.rcac.purdue.edu (VPN required or not) and document it here. -->

Next, set up a client using the [User Tools](usertools.md) guide.
