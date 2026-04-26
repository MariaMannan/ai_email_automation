"""Debug script to test Gemini API connectivity and find the root cause."""

import os
import time
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
print(f"[1] API Key found: {'Yes' if api_key else 'No'}")
print(f"[1] API Key (first 10 chars): {api_key[:10]}..." if api_key else "")

# ── Test 1: Default config (v1beta - library default) ──
print("\n" + "="*60)
print("[TEST 1] Using DEFAULT endpoint (v1beta - library default)")
print("="*60)
try:
    import google.generativeai as genai
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.0-flash")
    print("[2] Model created successfully")
    print("[3] Sending test prompt...")
    start = time.time()
    response = model.generate_content("Say hello in one sentence.")
    elapsed = time.time() - start
    print(f"[4] Response received in {elapsed:.2f}s")
    print(f"[5] Response text: {response.text[:200]}")
    print("[TEST 1] ✅ SUCCESS with default endpoint")
except Exception as e:
    print(f"[TEST 1] ❌ FAILED: {type(e).__name__}: {e}")

# ── Test 2: Custom v1 endpoint ──
print("\n" + "="*60)
print("[TEST 2] Using CUSTOM endpoint (v1)")
print("="*60)
try:
    import importlib
    import google.generativeai as genai2
    importlib.reload(genai2)
    genai2.configure(
        api_key=api_key,
        client_options={"api_endpoint": "generativelanguage.googleapis.com/v1"},
    )
    model2 = genai2.GenerativeModel("gemini-2.0-flash")
    print("[2] Model created successfully")
    print("[3] Sending test prompt...")
    start = time.time()
    response2 = model2.generate_content("Say hello in one sentence.")
    elapsed = time.time() - start
    print(f"[4] Response received in {elapsed:.2f}s")
    print(f"[5] Response text: {response2.text[:200]}")
    print("[TEST 2] ✅ SUCCESS with v1 endpoint")
except Exception as e:
    print(f"[TEST 2] ❌ FAILED: {type(e).__name__}: {e}")

# ── Test 3: Direct REST API call to v1 ──
print("\n" + "="*60)
print("[TEST 3] Direct REST API call to v1 endpoint")
print("="*60)
try:
    import requests
    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={api_key}"
    payload = {"contents": [{"parts": [{"text": "Say hello in one sentence."}]}]}
    print(f"[2] Calling: {url[:80]}...")
    start = time.time()
    resp = requests.post(url, json=payload, timeout=15)
    elapsed = time.time() - start
    print(f"[3] HTTP Status: {resp.status_code} in {elapsed:.2f}s")
    if resp.status_code == 200:
        data = resp.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        print(f"[4] Response text: {text[:200]}")
        print("[TEST 3] ✅ SUCCESS")
    else:
        print(f"[4] Error body: {resp.text[:300]}")
        print("[TEST 3] ❌ FAILED")
except Exception as e:
    print(f"[TEST 3] ❌ FAILED: {type(e).__name__}: {e}")
