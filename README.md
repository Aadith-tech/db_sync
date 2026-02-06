# DB Sync Tool

A Python utility to sync production MySQL databases to development environment using `mysqldump` and `mysql` client tools.

## Overview

This tool allows you to safely replicate your production MySQL database to your development environment with a single command.

```
[ PROD MySQL EC2 ]  ← read only
        ↓ mysqldump
[ DEV MySQL EC2 ]  ← Python script restores here
```

## Quick Start

### 1. Install Dependencies

```bash
# Install MySQL client tools
sudo apt-get install mysql-client-core-8.0  # Ubuntu/Debian
# or
sudo yum install mysql  # Amazon Linux 2
```

### 2. Configure Environment

Create a `.env` file:

```bash
DB_NAME=your_database
PROD_DB_HOST=prod-mysql.endpoint.amazonaws.com
PROD_DB_USER=prod_user
PROD_DB_PASS=your_password
DEV_DB_USER=dev_user
DEV_DB_PASS=your_password
```

### 3. Run Sync

```bash
python3 db_sync.py
```

## Features

✅ **Non-destructive PROD access** - Read-only operations using mysqldump  
✅ **Consistent snapshots** - Single transaction mode for data integrity  
✅ **Schema & Data** - Includes tables, routines, and triggers  
✅ **Automated scheduling** - Compatible with cron for scheduled syncs  
✅ **Error handling** - Built-in subprocess validation  

## Project Structure

```
db_sync/
├── db_sync.py          # Main sync script
├── config.md           # Detailed setup & configuration guide
├── README.md           # This file
└── screenshot/
    ├── prod_server.png       # Architecture visualization
    └── sync_dev_server.png   # Sync process diagram
```

## Requirements

- Python 3.7+
- MySQL Client 5.7+
- Network access to PROD MySQL (port 3306)
- Valid database credentials


