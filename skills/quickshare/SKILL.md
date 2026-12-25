---
name: quickshare
description: >-
  Use this skill when you need to share generated files, compiled PDFs, code snippets,
  diffs, or build artifacts with the user via a temporary 6-digit PIN and public web link
  (https://share.hellum.dev) using the local QuickShare service.
---

# QuickShare Service Integration

QuickShare is a fast, lightweight, self-destructing file and text sharing service accessible publicly at `https://share.hellum.dev`.

> [!IMPORTANT]
> **Strict 10-Minute Expiration**: Every share created through QuickShare automatically self-destructs after **10 minutes** (600 seconds). All database records and physical uploaded files are purged permanently from disk. Always remind the user of this 10-minute window.

---

## Service Specifications & Constraints

* **Public URL**: `https://share.hellum.dev/?code={6_DIGIT_PIN}`
* **Maximum File Size**: 100 MB per file
* **Maximum Total Share Size**: 100 MB across all files in a single share
* **Maximum Files Per Share**: 10 files
* **Maximum Text Length**: 50,000 characters
* **Authentication**: None required for local requests

---

## How to Share Artifacts

### Method 1: Using the Bundled Python Helper (Recommended)

The skill provides an automated helper script at [scripts/quickshare.py](./scripts/quickshare.py):

1. **Share a File**:
   ```bash
   python3 ~/.gemini/config/skills/quickshare/scripts/quickshare.py --file /path/to/artifact.pdf
   ```

2. **Share Text or Code Snippet**:
   ```bash
   python3 ~/.gemini/config/skills/quickshare/scripts/quickshare.py --text "Here is the SQL query: SELECT * FROM users;"
   ```

3. **Share Both File and Text Notes**:
   ```bash
   python3 ~/.gemini/config/skills/quickshare/scripts/quickshare.py --file report.pdf log.txt --text "Build logs and test results"
   ```

4. **Lookup or Burn a Share**:
   ```bash
   # Check if code is still active
   python3 ~/.gemini/config/skills/quickshare/scripts/quickshare.py --get 123456

   # Manually destroy/burn a share immediately
   python3 ~/.gemini/config/skills/quickshare/scripts/quickshare.py --burn 123456
   ```

---

### Method 2: Direct cURL Invocation

You can also call the REST endpoint directly with `curl`:

1. **Upload File**:
   ```bash
   curl -s -X POST "https://share.hellum.dev/api/shares" \
     -F "files=@/path/to/file.pdf"
   ```

2. **Upload Text**:
   ```bash
   curl -s -X POST "https://share.hellum.dev/api/shares" \
     -F "text=Hello from Antigravity"
   ```

3. **Parse Response**:
   The response is formatted as:
   ```json
   {
     "code": "849201",
     "expires_at": 1794652200,
     "expires_in_seconds": 600,
     "file_count": 1,
     "has_text": false
   }
   ```

---

## Response Formatting Rule for Antigravity

Whenever an upload completes, **never claim it succeeded without verifying the API response code and JSON payload**.

Present the result to the user clearly using this standard block:

> 🚀 **QuickShare Link Generated**
> * **PIN**: `849201`
> * **Direct Link**: [share.hellum.dev/?code=849201](https://share.hellum.dev/?code=849201)
> * ⏳ **Notice**: This share will automatically expire and delete itself in **10 minutes**.
