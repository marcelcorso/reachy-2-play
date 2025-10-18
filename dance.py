#!/usr/bin/env python3
"""
Make Reachy dance! A simple, repetitive dance routine.
"""

from reachy2_sdk import ReachySDK
import time


def main():
    # Connect to the emulator (or real robot)
    print("Connecting to Reachy...")
    reachy = ReachySDK(host='localhost')
    
    # Turn on all parts we'll use
    print("Warming up for the dance...")
    reachy.r_arm.turn_on()
    reachy.l_arm.turn_on()
    reachy.head.turn_on()
    
    time.sleep(1)
    
    # Define dance poses
    # Arms: [shoulder_pitch, shoulder_roll, elbow_yaw, elbow_pitch, wrist_roll, wrist_pitch, wrist_yaw]
    # Head (neck): [roll, pitch, yaw]
    
    # Pose 1: Arms up, head center
    pose1_r_arm = [
        -45,   # shoulder pitch - arms up
        -30,   # shoulder roll - arms out
        0,     # elbow yaw
        -90,   # elbow pitch - bent
        0, 0, 0
    ]
    
    pose1_l_arm = [
        -45,   # shoulder pitch - arms up
        30,    # shoulder roll - arms out (opposite side)
        0,     # elbow yaw
        -90,   # elbow pitch - bent
        0, 0, 0
    ]
    
    pose1_head = [0, 0, 0]  # looking straight
    
    # Pose 2: Arms down/side, head turn left
    pose2_r_arm = [
        -20,   # shoulder pitch - arms lower
        -45,   # shoulder roll - more to the side
        0,
        -45,   # elbow less bent
        0, 0, 0
    ]
    
    pose2_l_arm = [
        -20,   # shoulder pitch - arms lower
        45,    # shoulder roll - more to the side
        0,
        -45,   # elbow less bent
        0, 0, 0
    ]
    
    pose2_head = [0, 0, 30]  # turn left
    
    # Pose 3: Arms crossed, head turn right
    pose3_r_arm = [
        -30,   # shoulder pitch
        30,    # shoulder roll - cross to opposite side
        0,
        -70,
        0, 0, 0
    ]
    
    pose3_l_arm = [
        -30,   # shoulder pitch
        -30,   # shoulder roll - cross to opposite side
        0,
        -70,
        0, 0, 0
    ]
    
    pose3_head = [0, 0, -30]  # turn right
    
    # Pose 4: Arms wide, head look up
    pose4_r_arm = [
        -60,   # shoulder pitch
        -60,   # shoulder roll - wide
        0,
        -30,   # elbow straighter
        0, 0, 0
    ]
    
    pose4_l_arm = [
        -60,   # shoulder pitch
        60,    # shoulder roll - wide
        0,
        -30,   # elbow straighter
        0, 0, 0
    ]
    
    pose4_head = [0, 20, 0]  # look up
    
    # Dance sequence
    dance_moves = [
        ("Arms up, center", pose1_r_arm, pose1_l_arm, pose1_head),
        ("Arms side, look left", pose2_r_arm, pose2_l_arm, pose2_head),
        ("Arms cross, look right", pose3_r_arm, pose3_l_arm, pose3_head),
        ("Arms wide, look up", pose4_r_arm, pose4_l_arm, pose4_head),
    ]
    
    try:
        print("🎵 Let's dance! (Press Ctrl+C to stop) 🎵\n")
        
        move_duration = 0.8  # seconds for each movement
        hold_duration = 0.3  # pause between moves
        
        while True:
            for name, r_arm, l_arm, head in dance_moves:
                print(f"💃 {name}")
                
                # Move all parts simultaneously
                reachy.r_arm.goto(target=r_arm, duration=move_duration)
                reachy.l_arm.goto(target=l_arm, duration=move_duration)
                reachy.head.goto(target=head, duration=move_duration)
                
                # Wait for move to complete + a little pause
                time.sleep(move_duration + hold_duration)
                
    except KeyboardInterrupt:
        print("\n\n🎵 Dance finished! Taking a bow... 🎵")
    
    finally:
        # Return to rest position
        print("Returning to rest position...")
        rest_arms = [0, 0, 0, -90, 0, 0, 0]
        rest_head = [0, 0, 0]
        
        reachy.r_arm.goto(target=rest_arms, duration=1.5)
        reachy.l_arm.goto(target=rest_arms, duration=1.5)
        reachy.head.goto(target=rest_head, duration=1.5)
        time.sleep(2)
        
        # Turn off motors
        print("Cooling down...")
        reachy.r_arm.turn_off()
        reachy.l_arm.turn_off()
        reachy.head.turn_off()
        print("Done! 👏")


if __name__ == "__main__":
    main()

