#!/usr/bin/env python3
"""
Mobile base demo - Make Reachy drive in a square pattern
"""

from reachy2_sdk import ReachySDK
import time


def main():
    print("Connecting to Reachy...")
    reachy = ReachySDK(host='localhost')
    
    # Reset odometry to set current position as origin (0, 0, 0)
    print("Resetting odometry (current position = origin)...")
    reachy.mobile_base.reset_odometry()
    time.sleep(0.5)
    
    # Check current position
    odom = reachy.mobile_base.get_current_odometry()
    print(f"Current position: x={odom['x']:.2f}m, y={odom['y']:.2f}m, theta={odom['theta']:.1f}°")
    
    # Mobile base is already on, no need to turn_on()
    print(f"Mobile base status: {'ON' if reachy.mobile_base.is_on() else 'OFF'}")
    
    print("\n🚗 Starting square pattern drive...\n")
    
    # Define a square path (1 meter sides)
    square_path = [
        (1.0, 0.0, 0),      # Forward 1m
        (1.0, 1.0, 90),     # Turn left, move 1m
        (0.0, 1.0, 180),    # Turn left, move 1m
        (0.0, 0.0, 270),    # Turn left, move 1m
        (0.0, 0.0, 0),      # Back to start, face forward
    ]
    
    try:
        for i, (x, y, theta) in enumerate(square_path, 1):
            print(f"📍 Waypoint {i}: Moving to x={x}m, y={y}m, theta={theta}°")
            
            # Send goto command (wait=True makes it blocking)
            reachy.mobile_base.goto(
                x=x, 
                y=y, 
                theta=theta,
                wait=True,  # Wait until movement is complete
                distance_tolerance=0.05,  # 5cm tolerance
            )
            
            # Show current position
            odom = reachy.mobile_base.get_current_odometry()
            print(f"   Arrived at: x={odom['x']:.2f}m, y={odom['y']:.2f}m, theta={odom['theta']:.1f}°")
            
            time.sleep(0.5)  # Small pause between moves
        
        print("\n✓ Square complete!")
        
        print("\n🔄 Now let's try rotate_by()...")
        print("Spinning 360° in place...")
        reachy.mobile_base.rotate_by(360, wait=True)
        print("✓ Spin complete!")
        
        print("\n↔️  Now let's try translate_by()...")
        print("Moving forward 0.5m...")
        reachy.mobile_base.translate_by(x=0.5, y=0.0, wait=True)
        print("✓ Translation complete!")
        
        # Final position
        odom = reachy.mobile_base.get_current_odometry()
        print(f"\nFinal position: x={odom['x']:.2f}m, y={odom['y']:.2f}m, theta={odom['theta']:.1f}°")
        
    except KeyboardInterrupt:
        print("\n\nStopped by user!")
    except Exception as e:
        print(f"\nError: {e}")
    
    print("\n🏁 Demo complete!")


if __name__ == "__main__":
    main()

