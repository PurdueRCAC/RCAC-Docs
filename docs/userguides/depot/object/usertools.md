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

# User Tools

Any S3-compatible client can use the Depot Object Store. This page shows how to configure three common tools, `rclone`, `s3cmd`, and Python `boto3`, plus the Cyberduck graphical client. Each example uses the endpoint `https://s3.rcac.purdue.edu` and the keys you get from [`mykeys`](acl.md#getting-your-keys).

In the examples below, replace `bucketname` with the name of your bucket.

!!! tip
    Uploading many small files one at a time is slow because each object is a separate request. Before uploading a directory of small files, see [Planning for Performance](concepts.md#planning-for-performance).

## Rclone

[`rclone`](https://rclone.org/) is a command-line tool for syncing and copying data to and from cloud and object storage.

### 1. Install `rclone`

Check whether `rclone` is available as a module on your cluster:

```bash
module avail rclone
```

If it is listed, load it with `module load rclone`, even if an `rclone` command is already available. The system copy of `rclone` on some clusters is older and lacks some features, such as [versioning](#turn-on-versioning). Otherwise, or on your own computer, [download and install `rclone`](https://rclone.org/downloads/). Confirm it works with `rclone version`.

!!! note
    `rclone` is not installed on the Data Depot server, `data.rcac.purdue.edu`. If you work from that server, use [`s3cmd`](#s3cmd) instead.

### 2. Create a remote

Run the interactive configuration:

```bash
rclone config
```

In the menu:

1. Type `n` to create a new remote and give it a name, for example `depot-s3`.
2. For the storage type, choose `s3` (Amazon S3 Compliant Storage Providers).
3. For the provider, choose `Ceph` (Ceph Object Storage).
4. For `env_auth`, choose `false` to enter keys now, or `true` to read them from the `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` environment variables.
5. Enter your **Access Key ID** and **Secret Access Key** from `mykeys`.
6. Leave **region** and **location constraint** blank.
7. For **endpoint**, enter `https://s3.rcac.purdue.edu`.
8. Accept the defaults for the remaining prompts, then confirm and save.

### 3. Example configuration file

`rclone` stores its configuration in `~/.config/rclone/rclone.conf`. A working Depot Object remote looks like this:

```ini
[depot-s3]
type = s3
provider = Ceph
access_key_id = YOUR_ACCESS_KEY
secret_access_key = YOUR_SECRET_KEY
endpoint = https://s3.rcac.purdue.edu
force_path_style = true
acl = private
```

Restrict the file so only you can read it:

```bash
chmod 600 ~/.config/rclone/rclone.conf
```

### Common `rclone` commands

| Task | Command |
|------|---------|
| List buckets | `rclone lsd depot-s3:` |
| Make a bucket | `rclone mkdir depot-s3:bucketname` |
| List objects in a bucket | `rclone ls depot-s3:bucketname` |
| List "folders" (prefixes) | `rclone lsd depot-s3:bucketname` |
| Upload a file | `rclone copy myfile.txt depot-s3:bucketname` |
| Upload a directory | `rclone copy mydir depot-s3:bucketname/mydir` |
| Download a directory | `rclone copy depot-s3:bucketname/mydir ./mydir` |
| Mirror a directory | `rclone sync mydir depot-s3:bucketname/mydir` |
| Show progress during transfer | add `--progress` (or `-P`) |

!!! warning
    `rclone sync` deletes files at the destination that do not exist in the source. Run it with `--dry-run` first to preview the changes.

### Turn on versioning

Versioning keeps earlier versions of objects in a bucket when they are overwritten or deleted. It is not a backup; see [Object Storage Concepts](concepts.md#when-to-use-depot-object). Turning on versioning requires `rclone` 1.59 or later, so load the module first:

```bash
module load rclone
rclone backend versioning depot-s3:bucketname Enabled
```

To check the versioning status of a bucket, run the command without a state. It prints `Unversioned`, `Enabled`, or `Suspended`:

```bash
rclone backend versioning depot-s3:bucketname
```

Once versioning is turned on, it cannot be turned off, only suspended with `Suspended`. Earlier versions that are already stored remain until you delete them.

## s3cmd

[`s3cmd`](https://s3tools.org/s3cmd) is a command-line tool for managing buckets and transferring data to and from S3-compatible storage.

!!! note
    `s3cmd` reads a single configuration file (`~/.s3cfg` by default). To work with more than one S3 service, such as Depot Object and Anvil Object Storage, keep a separate file for each and select it with `--config`.

### 1. Check that `s3cmd` is available

`s3cmd` is installed on the Negishi, Gilbreth, and Gautschi login nodes and on the Data Depot server, `data.rcac.purdue.edu`. Confirm it is available:

```bash
s3cmd --version
```

On your own computer, install it with `pip install s3cmd` or [download it from the s3cmd website](https://s3tools.org/download).

### 2. Configure `s3cmd`

Run:

```bash
s3cmd --configure
```

When prompted, enter:

- **Access Key** and **Secret Key:** your keys from `mykeys`.
- **Default Region:** leave blank.
- **S3 Endpoint:** `s3.rcac.purdue.edu`
- **DNS-style bucket+hostname template:** `s3.rcac.purdue.edu`
- **Use HTTPS protocol:** `Yes`

Accept the defaults for the remaining prompts, test the connection, and save.

### 3. Example configuration file

The relevant lines of `~/.s3cfg` look like this:

```ini
[default]
access_key = YOUR_ACCESS_KEY
secret_key = YOUR_SECRET_KEY
host_base = s3.rcac.purdue.edu
host_bucket = s3.rcac.purdue.edu
use_https = True
```

Setting `host_bucket` to the same value as `host_base` makes `s3cmd` put the bucket name in the URL path, which is how the Depot Object endpoint is addressed.

Restrict the file so only you can read it:

```bash
chmod 600 ~/.s3cfg
```

### Common `s3cmd` commands

| Task | Command |
|------|---------|
| List buckets | `s3cmd ls` |
| Make a bucket | `s3cmd mb s3://bucketname` |
| List objects in a bucket | `s3cmd ls s3://bucketname` |
| Upload a file | `s3cmd put myfile.txt s3://bucketname/` |
| Upload a directory | `s3cmd put -r mydir s3://bucketname/` |
| Download a file | `s3cmd get s3://bucketname/myfile.txt` |
| Download a directory | `s3cmd get -r s3://bucketname/mydir` |
| Delete an object | `s3cmd del s3://bucketname/myfile.txt` |
| Show debugging output | add `--debug` |

## Python boto3

[`boto3`](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) is the AWS SDK for Python. It works with the Depot Object Store when you set a custom endpoint.

### 1. Install boto3

Current versions of `boto3` require a recent Python. The default system `python3` on RCAC clusters is too old and installs an outdated `boto3`, so load the `conda` module first, then install `boto3` into a Python virtual environment:

```bash
module load conda
python3 -m venv ~/boto3-env
source ~/boto3-env/bin/activate
pip install --upgrade pip boto3
```

Confirm the installed version:

```bash
python -c "import boto3; print(boto3.__version__)"
```

!!! note
    If you created an environment with the system `python3` before, delete it (`rm -rf ~/boto3-env`) and create it again after running `module load conda`.

### 2. Provide credentials

The recommended approach is to keep keys out of your code and supply them as environment variables. `boto3` reads `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` automatically.

```bash
export AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY
export AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY
```

Then create a client that points at the Depot Object endpoint:

```python
import boto3

s3 = boto3.client("s3", endpoint_url="https://s3.rcac.purdue.edu")
```

!!! tip
    `boto3` 1.28.57 and later also read the endpoint from the `AWS_ENDPOINT_URL` environment variable. If you set `AWS_ENDPOINT_URL=https://s3.rcac.purdue.edu`, you can create the client with `boto3.client("s3")`. Older versions ignore this variable and send requests to Amazon AWS instead, which fail with an `InvalidAccessKeyId` error. If you see that error, pass `endpoint_url` explicitly or upgrade `boto3`.

### 3. Common `boto3` operations

**List buckets**

```python
for bucket in s3.list_buckets()["Buckets"]:
    print(bucket["Name"])
```

**Make a bucket**

```python
s3.create_bucket(Bucket="bucketname")
```

**List objects in a bucket** (uses a paginator so it works for buckets with more than 1,000 objects)

```python
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket="bucketname", Prefix="mydir/"):
    for obj in page.get("Contents", []):
        print(obj["Key"], obj["Size"])
```

**Upload and download a file**

```python
s3.upload_file("myfile.txt", "bucketname", "mydir/myfile.txt")
s3.download_file("bucketname", "mydir/myfile.txt", "myfile.txt")
```

**Upload a directory**

```python
import os

local_dir = "mydir"
for root, _, files in os.walk(local_dir):
    for name in files:
        local_path = os.path.join(root, name)
        key = os.path.join(local_dir, os.path.relpath(local_path, local_dir))
        s3.upload_file(local_path, "bucketname", key)
```

**Read an object without saving it to disk**

```python
obj = s3.get_object(Bucket="bucketname", Key="mydir/myfile.txt")
data = obj["Body"].read()
```

**Delete an object**

```python
s3.delete_object(Bucket="bucketname", Key="mydir/myfile.txt")
```

## Cyberduck

[Cyberduck](https://cyberduck.io/) is a free graphical client for Windows and macOS.

1. [Download and install Cyberduck](https://cyberduck.io/download/), then launch it.
2. Click **Open Connection**.
3. Select **Amazon S3** from the connection type menu.
4. Set **Server** to `s3.rcac.purdue.edu` and **Port** to `443`.
5. Enter your **Access Key ID** and **Secret Access Key** from `mykeys`.
6. Click **Connect**.

Once connected, you can browse buckets, drag and drop files to upload or download them, and right-click for more actions. See the [Cyberduck documentation](https://docs.cyberduck.io/) for details.
