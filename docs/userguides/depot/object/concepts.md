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
| **Retention** | Persistent (never purged) | Persistent (never purged) | Subject to purge |

!!! tip
    If your application expects to open, seek, and rewrite files in place, use the [Data Depot filesystem](../overview.md) instead. Object storage is best when your code reads and writes whole objects through the S3 API.

## The Object Model

### Objects

An **object** is the basic unit of storage. Each object bundles:

- **The data**, such as a `.csv` dataset, a model checkpoint, or a `.tar.gz` archive.
- **Metadata** that describes the data, such as size, last-modified time, and optional custom key/value tags.
- **A key**, the unique name used to find the object inside a bucket.

Objects are written and read as a whole. To change part of an object, upload a new version of it.

### Buckets

A **bucket** is a top-level container for objects. Buckets cannot be nested inside other buckets. Choose descriptive bucket names that include your group or project name (for example, `mylab-raw-images`).

### Keys and Prefixes

The **key** is the full name of an object. Object storage has no real directories, but slashes in a key let tools present a folder-like view.

- If you upload a file as `project1/data/results.txt`, the key is the entire string `project1/data/results.txt`.
- The leading portion `project1/data/` is a **prefix**. Tools such as `rclone` and `s3cmd` use prefixes to display "folders," even though every object in the bucket is stored at the same level.

### Metadata

Every object has system metadata (such as size and last-modified date) and can carry custom metadata. Custom metadata lets you tag objects with information like an experiment ID or instrument name, so you can organize large collections without opening each object.
