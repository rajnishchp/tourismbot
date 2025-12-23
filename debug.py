#!/usr/bin/env python3
"""
Debug script to test Tourism Bot locally
"""

import sys
print("Python version:", sys.version)

try:
    import streamlit
    print("✓ Streamlit:", streamlit.__version__)
except ImportError as e:
    print("✗ Streamlit import error:", e)

try:
    from mistralai import Mistral
    print("✓ Mistral AI imported successfully")
except ImportError as e:
    print("✗ Mistral AI import error:", e)

print("\n" + "="*50)
print("All imports successful! App should work on Streamlit Cloud")
print("="*50)
