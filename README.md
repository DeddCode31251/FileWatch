# FileWatch: File Integrity Monitor

**scanning or attacking systems you do not own or have written permission to test is illegal, and this tool only monitors your own test folder.**

## Before Modification:
<img width="598" height="312" alt="image" src="https://github.com/user-attachments/assets/d6819c86-5f88-483d-abd7-30e4bccb95ef" />


## After Modification:
<img width="595" height="333" alt="Screenshot From 2026-12-09 12-12-31" src="https://github.com/user-attachments/assets/3c4df127-1535-4901-a558-b6b67d210b9e" />

## With sha1:
<img width="598" height="312" alt="image" src="https://github.com/user-attachments/assets/3b6762c2-86da-4961-90c8-d12888d8163d" />

## Overview
FileWatch is a simple file integrity monitoring tool built with Python.

It calculates the SHA-256 hash of every file inside a designated test folder. By comparing hashes, users can identify if a file has been modified.

# Installation
>> Clone the repo:
```
https://github.com/DeddCode31251/FileWatch/
```

>> Navigate into the project:
```
cd FileWatch
```

>> Usage
```
python3 filewatch.py -a sha256
python3 filewatch.py -a sha1
```

# Author 
Mark Richard

# License
MIT
