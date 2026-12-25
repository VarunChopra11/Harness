#!/usr/bin/env python3
"""
QuickShare CLI helper for Antigravity.
Uploads text snippets and files to the local QuickShare service (port 8000).
Returns the 6-digit retrieval PIN and the public web link (https://share.hellum.dev).
"""

import sys
import os
import argparse
import json
import mimetypes
import uuid
import urllib.request
import urllib.error

QUICKSHARE_API = "http://share.hellum.dev/api/shares"
PUBLIC_BASE_URL = "https://share.hellum.dev"


def create_multipart_body(fields, files):
    boundary = f"----QuickShareBoundary{uuid.uuid4().hex}"
    body = bytearray()

    for name, value in fields.items():
        if value is None:
            continue
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8"))
        body.extend(str(value).encode("utf-8"))
        body.extend(b"\r\n")

    for file_path in files:
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        filename = os.path.basename(file_path)
        mime_type, _ = mimetypes.guess_type(filename)
        mime_type = mime_type or "application/octet-stream"

        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(
            f'Content-Disposition: form-data; name="files"; filename="{filename}"\r\n'
            f"Content-Type: {mime_type}\r\n\r\n".encode("utf-8")
        )
        with open(file_path, "rb") as f:
            body.extend(f.read())
        body.extend(b"\r\n")

    body.extend(f"--{boundary}--\r\n".encode("utf-8"))
    content_type = f"multipart/form-data; boundary={boundary}"
    return body, content_type


def upload_share(text=None, files=None):
    files = files or []
    if not text and not files:
        print("Error: You must provide text content (--text) or at least one file (--file).", file=sys.stderr)
        sys.exit(1)

    fields = {}
    if text:
        fields["text"] = text

    body, content_type = create_multipart_body(fields, files)
    req = urllib.request.Request(QUICKSHARE_API, data=body, method="POST")
    req.add_header("Content-Type", content_type)
    req.add_header("User-Agent", "Antigravity-QuickShare/1.0")

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            code = data.get("code")
            expires_in = data.get("expires_in_seconds", 600)
            mins = expires_in // 60
            file_count = data.get("file_count", 0)
            has_text = data.get("has_text", False)

            print("=" * 50)
            print("🚀 QUICKSHARE UPLOAD SUCCESSFUL")
            print("=" * 50)
            print(f"🔑 Sharing PIN : {code}")
            print(f"🔗 Web Link    : {PUBLIC_BASE_URL}/?code={code}")
            print(f"⏳ Expiration  : {mins} minutes ({expires_in} seconds) - TEMPORARY")
            print(f"📦 Contents    : {file_count} file(s) | Text included: {has_text}")
            print("=" * 50)
            return code
    except urllib.error.HTTPError as e:
        err_msg = e.read().decode("utf-8", errors="replace")
        print(f"QuickShare upload failed (HTTP {e.code}): {err_msg}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Failed to connect to QuickShare at {QUICKSHARE_API}: {e.reason}", file=sys.stderr)
        sys.exit(1)


def get_share(code):
    url = f"{QUICKSHARE_API}/{code}"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            print(json.dumps(data, indent=2))
    except urllib.error.HTTPError as e:
        print(f"Lookup failed (HTTP {e.code}): {e.reason}", file=sys.stderr)
        sys.exit(1)


def burn_share(code):
    url = f"{QUICKSHARE_API}/{code}"
    req = urllib.request.Request(url, method="DELETE")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f"Share {code} deleted successfully.")
    except urllib.error.HTTPError as e:
        print(f"Burn failed (HTTP {e.code}): {e.reason}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="QuickShare CLI tool for Antigravity")
    parser.add_argument("--text", "-t", type=str, help="Text, code snippet, or notes to share")
    parser.add_argument("--file", "-f", nargs="+", help="File(s) to attach to share (max 10)")
    parser.add_argument("--get", "-g", type=str, help="Lookup details of existing 6-digit share code")
    parser.add_argument("--burn", "-b", type=str, help="Immediately delete/burn an active share by code")

    args = parser.parse_args()

    if args.get:
        get_share(args.get)
    elif args.burn:
        burn_share(args.burn)
    else:
        upload_share(text=args.text, files=args.file)


if __name__ == "__main__":
    main()
