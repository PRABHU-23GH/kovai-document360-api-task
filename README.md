# Document360 Drive Folder API – Migration Task (Python)

This repository contains my solution for the **Intern – Migration Drive task** assigned by **Kovai.co / Document360**.

The goal of this task is to demonstrate basic API handling using Python, including:
- Calling REST APIs using `requests`
- Working with JSON request/response
- Logging request details (URL, headers, body)
- Logging response details (status code + output)
- Handling errors in a clean and professional way

---

## ✅ Task Requirements Covered

The following operations are implemented as per the task document:

### Task 1 – Fetch all Drive folders
- **Method:** GET  
- **Endpoint:** `https://apihub.document360.io/v2/Drive/Folders`

### Task 2 – Create a new folder
- **Method:** POST  
- **Endpoint:** `https://apihub.document360.io/v2/Drive/Folders`

### Task 3 – Rename the folder
- **Method:** PATCH (primary) / PUT (fallback attempt)  
- **Endpoint:** `https://apihub.document360.io/v2/Drive/Folders/{folderId}`

### Task 4 – Delete the folder
- **Method:** DELETE  
- **Endpoint:** `https://apihub.document360.io/v2/Drive/Folders/{folderId}`

---

## 📁 Project Files

| File | Description |
|------|------------|
| `main.py` | Python script for all API tasks |
| `README.md` | Setup steps + execution behavior |

---

## ⚙️ Setup Instructions

### 1) Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
2) Install dependencies
bash
Copy code
pip install requests
3) Configure API Token
In main.py, update this line:

python
Copy code
API_TOKEN = "PASTE_YOUR_TOKEN_HERE"
4) Run the program
bash
Copy code
python main.py
🖥️ Execution Notes / Observed Behavior
During execution in the provided API environment, the following responses were observed:

✅ GET /v2/Drive/Folders
Works successfully with 200 OK

Confirms token is valid and API connectivity is correct

❌ POST /v2/Drive/Folders
Returns 400 with error:

php
Copy code
'User Id' must not be empty.
Even after attempting userId in request body and common header formats, the error persists.

This suggests the backend expects server-side user context, or the provided token has restricted permission for create operations.

❌ PATCH /v2/Drive/Folders/{folderId}
Returns 403 Access Denied

Indicates update permission is restricted for the provided token.

❌ PUT /v2/Drive/Folders/{folderId}
Returns 405 Method Not Allowed

The endpoint does not support PUT for renaming in this API environment.

✅ Conclusion
API token works correctly for reading folders (GET)

Create/Update/Delete operations appear restricted in the current environment

This solution includes proper logging and error handling to demonstrate the full API flow as required.