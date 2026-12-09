#!/usr/bin/env python3
"""Generate one image with the OpenAI Images API.

usage: genimage.py "<prompt>" out.png [--size 1536x1024] [--quality medium]

Needs OPENAI_API_KEY, or a proxy that injects the credential (then any
placeholder value works). Prints the output path, or the API error.
"""
import base64, json, os, sys, urllib.request

def main():
    args = sys.argv[1:]
    if len(args) < 2:
        sys.exit(__doc__)
    prompt, out = args[0], args[1]
    opt = dict(zip(args[2::2], args[3::2]))
    body = json.dumps({
        "model": opt.get("--model", "gpt-image-2"),
        "prompt": prompt,
        "size": opt.get("--size", "1536x1024"),
        "quality": opt.get("--quality", "medium"),
    }).encode()
    key = os.environ.get("OPENAI_API_KEY", "sk-placeholder-replaced-by-proxy")
    req = urllib.request.Request(
        "https://api.openai.com/v1/images/generations", data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"image API error {e.code}: {e.read().decode()[:500]}")
    with open(out, "wb") as f:
        f.write(base64.b64decode(data["data"][0]["b64_json"]))
    print(out)

if __name__ == "__main__":
    main()
