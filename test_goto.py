#!/usr/bin/env python3
"""
Test to figure out the correct goto syntax
"""

from reachy2_sdk import ReachySDK
import inspect

reachy = ReachySDK(host='localhost')

# Get the goto method signature
print("goto method signature:")
print(inspect.signature(reachy.r_arm.goto))

# Also check the docstring
print("\ngoto docstring:")
print(reachy.r_arm.goto.__doc__)

