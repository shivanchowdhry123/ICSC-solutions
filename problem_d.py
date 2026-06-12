import sys
from collections import defaultdict

def processGame(events, H):
    """
    events: list of tuples (player, frame, attack_value)
        player: 1 or 2
        frame: non-negative integer
        attack_value: positive integer
    H: starting HP for both players

    Returns: [hp1, hp2] with each clamped to min 0
    """
    # Group events by frame to ensure frame-atomic damage evaluation
    frame_map = defaultdict(list)
    for player, frame, attack_value in events:
        frame_map[frame].append((player, attack_value))
        
    # Process game ticks chronologically
    sorted_frames = sorted(frame_map.keys())
    
    hp1, hp2 = H, H
    
    for frame in sorted_frames:
        damage_to_p1 = 0
        damage_to_p2 = 0
        
        # Accumulate all simultaneous actions within this frame tick
        for player, attack_value in frame_map[frame]:
            if player == 1:
                damage_to_p2 += attack_value
            elif player == 2:
                damage_to_p1 += attack_value
                
        # Resolve all accumulated damage atomically at the end of the frame
        hp1 = max(0, hp1 - damage_to_p1)
        hp2 = max(0, hp2 - damage_to_p2)
        
        # Check termination criteria only after frame actions have fully resolved
        if hp1 <= 0 or hp2 <= 0:
            break
            
    return [hp1, hp2]


# --- Main execution block. DO NOT MODIFY ---
if __name__ == "__main__":
    try:
        H = int(input().strip())
        n = int(input().strip())
        events = []
        for _ in range(n):
            parts = input().strip().split()
            events.append((int(parts[0]), int(parts[1]), int(parts[2])))

        result = processGame(events, H)
        print(f"{result[0]} {result[1]}")

    except ValueError as e:
        print(f"Input Error: {e}", file=sys.stderr)
        sys.exit(1)
    except EOFError:
        print("Error: Not enough input lines provided.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)