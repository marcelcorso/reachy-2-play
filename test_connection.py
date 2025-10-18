#!/usr/bin/env python3
"""
Simple test to check connection and print arm structure
"""

from reachy2_sdk import ReachySDK

print("Connecting to Reachy...")
reachy = ReachySDK(host='localhost')

print("\nConnection successful!")
print(f"Available parts: {[part for part in dir(reachy) if not part.startswith('_')]}")

print("\nRight arm attributes:")
print([attr for attr in dir(reachy.r_arm) if not attr.startswith('_')])

print("\nRight arm shoulder attributes:")
print([attr for attr in dir(reachy.r_arm.shoulder) if not attr.startswith('_')])

print("\nTrying to read current shoulder pitch position:")
current_pos = reachy.r_arm.shoulder.pitch.present_position
print(f"Current shoulder pitch: {current_pos}")

print("\nTurning on arm...")
reachy.r_arm.turn_on()

print("Test complete!")

