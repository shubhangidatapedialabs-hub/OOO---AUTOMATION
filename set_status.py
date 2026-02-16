import sys
import os

# Add parent directory to path to import ooo_checker
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Fix path assumption: if this is in scripts/ it needs to climb up, 
# but simply importing from current dir if we run it from root is easier.
# Let's assume we run this from the project root for simplicity in this MVP.
import ooo_checker

if __name__ == "__main__":
    if len(sys.argv) > 1:
        status = sys.argv[1].lower() == "true"
        ooo_checker.set_status(status)
        print(f"Set OOO status to: {status}")
    else:
        print("Usage: python set_status.py [true/false]")
        print(f"Current status: {ooo_checker.is_out_of_office()}")
