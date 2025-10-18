#!/usr/bin/env python3
"""
Test script to explore the mobile base API
"""

from reachy2_sdk import ReachySDK
import inspect

print("Connecting to Reachy...")
reachy = ReachySDK(host='localhost')

print("\n=== Mobile Base Attributes ===")
attrs = [attr for attr in dir(reachy.mobile_base) if not attr.startswith('_')]
for attr in attrs:
    print(f"  - {attr}")

print("\n=== Checking for common methods ===")

# Check goto
if hasattr(reachy.mobile_base, 'goto'):
    print("\n✓ mobile_base.goto exists!")
    print(f"Signature: {inspect.signature(reachy.mobile_base.goto)}")
    if reachy.mobile_base.goto.__doc__:
        print(f"Doc: {reachy.mobile_base.goto.__doc__[:300]}...")

# Check move methods
for method_name in ['move', 'move_forward', 'move_backward', 'rotate', 'set_speed']:
    if hasattr(reachy.mobile_base, method_name):
        method = getattr(reachy.mobile_base, method_name)
        print(f"\n✓ mobile_base.{method_name} exists!")
        print(f"Signature: {inspect.signature(method)}")

print("\n=== Current State ===")
print(f"Is on: {reachy.mobile_base.is_on()}")

print("\n=== Done! ===")

