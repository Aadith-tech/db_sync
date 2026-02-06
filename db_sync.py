import subprocess
import os
from datetime import datetime

DB = os.environ["DB_NAME"]

dump_file = f"/tmp/prod_dump_{datetime.now().strftime('%Y%m%d%H%M%S')}.sql"

print("Dumping PROD database")

dump_cmd = [
    "mysqldump",
    "-h", os.environ["PROD_DB_HOST"],
    "-u", os.environ["PROD_DB_USER"],
    f"-p{os.environ['PROD_DB_PASS']}",
    "--single-transaction",
    "--quick",
    "--routines",
    "--triggers",
    "--no-tablespaces",
    DB
]

with open(dump_file, "w") as f:
    subprocess.run(dump_cmd, stdout=f, check=True)

print("Dropping DEV database tables")

drop_cmd = [
    "mysql",
    "-u", os.environ["DEV_DB_USER"],
    f"-p{os.environ['DEV_DB_PASS']}",
    "-e", f"DROP DATABASE IF EXISTS {DB}; CREATE DATABASE {DB};"
]
subprocess.run(drop_cmd, check=True)

print("Restoring dump into DEV")

restore_cmd = [
    "mysql",
    "-u", os.environ["DEV_DB_USER"],
    f"-p{os.environ['DEV_DB_PASS']}",
    DB
]

with open(dump_file, "r") as f:
    subprocess.run(restore_cmd, stdin=f, check=True)

print("sync completed successfully")