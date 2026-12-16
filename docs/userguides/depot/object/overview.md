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

# Depot Object Overview

As with the community clusters, research labs can purchase capacity in the Depot Object Store through the [RCAC purchase page](https://www.rcac.purdue.edu/purchase). For more information, [contact us](https://www.rcac.purdue.edu/help).

## Depot Object Features

The Depot Object Store offers research groups that need centralized S3 object storage the following features and benefits.

- **Available**

    To any Purdue research group as a purchase in increments of 1 TB at a competitive annual price. **Participation in the Community Cluster program is not required.**

- **Accessible**

    Access to the Depot Object Store is through S3-compatible APIs at `https://s3.rcac.purdue.edu`. Applications that are not written for S3 interfaces should continue to use the [Data Depot filesystem](../overview.md).

- **Capable**

    The Depot Object Store facilitates programmatic workflows for your research group, going beyond the limitations of files on a shared filesystem. It is an ideal place to store group datasets, models, and raw data. Other good uses include workflows that extend beyond Purdue and workflows running on a cloud provider.

- **Controllable Access**

    Access controls are simple and powerful with the Depot Object service. Applications, workflows, infrastructure, and users can be assigned access capabilities to shared data buckets, all encrypted and protected by strong key authentication. See [Credentials and Access Control](acl.md).

- **Data Retention**

    All data kept in the Depot Object Store remains owned by the research group's lead faculty. Data stays with the research group, unaffected by turnover, which can head off potentially difficult disputes.

- **Never Purged**

    The Depot Object Store is never subject to purging.

- **Reliable**

    The Depot Object Store is redundant and protected against hardware failures by Ceph replication and erasure coding.

    !!! warning "No backups"
        Buckets in the Depot Object Store are **not backed up**. Replication protects against hardware failure, but it does not protect against accidental deletion or overwriting. Keep a separate copy of any data you cannot afford to lose. You can [turn on versioning](usertools.md#turn-on-versioning) for a bucket to help recover from mistakes, but versioning is not a backup; see [Object Storage Concepts](concepts.md#when-to-use-depot-object).

- **Restricted Data**

    The Depot Object Store **is** suitable for non-HIPAA human subjects data. See the Data Depot [FAQ](../faqs.md#what-do-i-need-to-do-in-order-to-store-non-hipaa-human-subjects-data-in-the-data-depot) for a data security statement for your IRB documentation. The Depot Object Store is **not** approved for regulated data, including HIPAA, ePHI, FISMA, or ITAR data.

## Depot Object Hardware Details

The Depot Object Store is built on a high-performance Ceph storage solution with an initial total capacity of over 4 PB. This storage is redundant and reliable, with APIs accessible from any Purdue network.

!!! note
    The Depot Object Store is separate from [Anvil Object Storage](../../anvil/objectstorage/index.md), which serves Anvil allocations from its own endpoint, `https://s3.anvil.rcac.purdue.edu`.
