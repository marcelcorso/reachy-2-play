#!/usr/bin/env python3
"""
Test to figure out the correct head API
"""

from reachy2_sdk import ReachySDK
import inspect

reachy = ReachySDK(host='localhost')

print("Head attributes:")
print([attr for attr in dir(reachy.head) if not attr.startswith('_')])

print("\nHead.neck attributes:")
print([attr for attr in dir(reachy.head.neck) if not attr.startswith('_')])

# Check if head has goto
if hasattr(reachy.head, 'goto'):
    print("\n✓ reachy.head.goto exists!")
    print("Signature:", inspect.signature(reachy.head.goto))
else:
    print("\n✗ reachy.head.goto does NOT exist")

