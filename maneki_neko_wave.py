#!/usr/bin/env python3
"""
Make Reachy wave like a Maneki Neko (Japanese lucky cat)
"""

from reachy2_sdk import ReachySDK
import time


def main():
    # Connect to the emulator (or real robot)
    print("Connecting to Reachy...")
    reachy = ReachySDK(host='localhost')
    
    # Set right arm to stiff mode
    print("Setting arm to stiff mode...")
    reachy.r_arm.turn_on()
    
    # Give it a moment to turn on
    time.sleep(1)
    
    # Define wave positions as list of 7 joint values (in degrees)
    # Order: shoulder_pitch, shoulder_roll, elbow_yaw, elbow_pitch, wrist_roll, wrist_pitch, wrist_yaw

    wave_up = [
        -190,  # shoulder pitch
        -20,    # shoulder roll
        0,    # elbow yaw
        180,  # elbow pitch
        0,    # wrist roll
        0,    # wrist pitch
        0,    # wrist yaw
    ]
    
    wave_down = [
        -130,  # shoulder pitch - arm down
        -20,    # shoulder roll
        0,    # elbow yaw
        180,  # elbow pitch
        0,    # wrist roll
        0,    # wrist pitch
        0,    # wrist yaw
    ]   
    
    try:
        print("Starting Maneki Neko wave... (Press Ctrl+C to stop)")
        
        while True:
            # Wave up
            print("Wave up...")
            reachy.r_arm.goto(target=wave_up, duration=0.5)
            time.sleep(0.5)
            
            # Wave down
            print("Wave down...")
            reachy.r_arm.goto(target=wave_down, duration=0.5)
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\nStopping wave...")
    
    finally:
        # Set arm back to compliant mode
        print("Setting arm to compliant mode...")
        reachy.r_arm.turn_off()
        print("Done!")


if __name__ == "__main__":
    main()

