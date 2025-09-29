#!/usr/bin/env python3
"""
Password Hash Generator & Verifier using Argon2.
"""

import sys
import getpass
from argon2 import PasswordHasher, exceptions

# Create an Argon2 hasher with recommended settings
ph = PasswordHasher(
    time_cost=2,       # Number of iterations
    memory_cost=102400,  # 100 MB
    parallelism=8,     # Number of threads
    hash_len=32        # Length of hash
)

def hash_password():
    print("\n🔐 Password Hash Generator")
    pw = getpass.getpass("Enter password: ")
    if not pw:
        print("❌ Password cannot be empty.")
        return
    hash = ph.hash(pw)
    print("\n✅ Hashed password (store this securely):")
    print(hash)

def verify_password():
    print("\n🔍 Password Verifier")
    stored_hash = input("Enter stored hash: ").strip()
    pw = getpass.getpass("Enter password to verify: ")
    try:
        if ph.verify(stored_hash, pw):
            print("✅ Password is correct.")
            if ph.check_needs_rehash(stored_hash):
                print("ℹ️  Consider rehashing with updated parameters.")
        else:
            print("❌ Password is incorrect.")
    except exceptions.VerifyMismatchError:
        print("❌ Password is incorrect.")
    except Exception as e:
        print("⚠️ Error verifying password:", e)

def show_help():
    print("Usage:")
    print("  python password_tool.py hash     # To hash a password")
    print("  python password_tool.py verify   # To verify a password against a hash")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        show_help()
        sys.exit(1)

    mode = sys.argv[1].lower()

    if mode == "hash":
        hash_password()
    elif mode == "verify":
        verify_password()
    else:
        show_help()
