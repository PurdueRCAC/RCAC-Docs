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

# Object Storage Concepts

Object storage works differently from the Data Depot filesystem, home, and scratch directories. A filesystem is hierarchical (folders inside folders) and is accessed with ordinary file operations. Object storage is flat and is accessed over HTTPS through an API.

## When to Use Depot Object

| Feature | Depot Object (S3) | Data Depot (filesystem) | Cluster Scratch |
|---------|-------------------|-------------------------|-----------------|
| **Primary protocol** | S3 REST API (HTTPS) | POSIX filesystem, SMB, Globus | POSIX filesystem |
| **Best for** | Datasets, models, and raw data used by programs and pipelines; workflows that span Purdue and cloud platforms | Shared group files, software, scripts, and documents | High-speed working space for running jobs |
| **Access method** | S3 tools and SDKs (`rclone`, `s3cmd`, `boto3`) | Native OS commands, network drive | Native OS commands |
| **Reachable from** | Any Purdue network | Community cluster nodes, campus network drive, Globus | Cluster nodes |
| **Retention** | Persistent (never purged); no snapshots or backup | Persistent (never purged) | Subject to purge |

!!! warning "No backups"
    Depot Object buckets have no snapshots and are not backed up. Unless you [turn on versioning](usertools.md#turn-on-versioning) for a bucket, objects that you delete or overwrite cannot be recovered. Keep a separate copy of any data you cannot afford to lose.

    **Versioning** is an optional S3 feature that you can turn on for a bucket. It keeps earlier versions of an object when the object is overwritten or deleted, so you can recover from mistakes. Versioning is **not a backup**: earlier versions are stored in the same bucket on the same system, and each version is a full copy that uses storage space. To turn it on, see [Turn on versioning](usertools.md#turn-on-versioning). For background, see [Ceph's versioning and object lock overview](https://ceph.io/en/news/blog/2025/rgw-deep-dive-3/).

!!! tip
    If your application needs a regular filesystem, for example to modify files in place, use the [Data Depot filesystem](../overview.md) instead. Object storage is best when your code reads and writes whole objects through the S3 API.

## The Object Model

### Objects

An **object** is the basic unit of storage. Each object bundles:

- **The data**, such as a `.csv` dataset, a model checkpoint, or a `.tar.gz` archive.
- **Metadata** that describes the data, such as size, last-modified time, and optional custom key/value pairs.
- **A key**, the unique name used to find the object inside a bucket.

Objects are written as a whole. To change part of an object, upload the entire object again.

### Buckets

A **bucket** is a top-level container for objects. Buckets cannot be nested inside other buckets. Choose descriptive bucket names that include your group or project name (for example, `mylab-raw-images`).

### Keys and Prefixes

The **key** is the full name of an object. Object storage has no real directories, but slashes in a key let tools present a folder-like view.

- If you upload a file as `project1/data/results.txt`, the key is the entire string `project1/data/results.txt`.
- The leading portion `project1/data/` is a **prefix**. Tools such as `rclone` and `s3cmd` use prefixes to display "folders," even though every object in the bucket is stored at the same level.

### Metadata

Every object has system metadata (such as size and last-modified date) and can carry custom metadata that you set when you upload it, such as an experiment ID or instrument name. You can read an object's metadata without downloading the object itself.

## Planning for Performance

### Objects per Bucket

How many objects to keep in one bucket depends on how your application uses it. Listing a bucket gets slower as the number of objects grows.

- If your application can tolerate a listing that takes a while to complete, a bucket with as many as 100 million objects is fine.
- If your application needs listings to return quickly, for example when a tool presents the bucket like a mounted filesystem and runs `ls`, keep each bucket under about 100,000 objects and spread your data across multiple buckets.

### Per-Object Request Overhead

Every object you upload or download is a separate request, and each request carries connection and session overhead. For objects smaller than about 64 KB, this overhead takes most of the transfer time. Uploading many small files one at a time means spending most of your time making connections rather than moving data.

If you have a directory of many small files, bundle them into an archive and upload one object instead. For example, rather than syncing the directory file by file:

```bash
s3cmd sync src/ s3://bucketname/src/
```

create a single archive and upload that:

```bash
tar cvf src.tar src
s3cmd put src.tar s3://bucketname/src.tar
```

The difference can be large. In one test from a Negishi login node, uploading a directory of 500 files of 4 KB each (2 MB total):

| Method | Objects uploaded | Time |
|--------|------------------|------|
| `s3cmd sync src/ s3://bucketname/src/` | 500 | about 18 seconds |
| `tar cvf src.tar src` and `s3cmd put src.tar s3://bucketname/src.tar` | 1 | under 1 second |

Actual times vary with network conditions and load, but the gap grows with the number of small files.

Keep in mind how you will read the data back. To get a single file out of an archive, you must first download the whole archive, so group files that you use together.
