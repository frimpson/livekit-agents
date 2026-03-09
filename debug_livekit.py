# debug_livekit.py
import sys
import os

print("=== Python Environment Debug ===")
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print(f"Current working directory: {os.getcwd()}")

print("\n=== Python Path ===")
for i, path in enumerate(sys.path):
    print(f"{i}: {path}")

print("\n=== Virtual Environment Check ===")
venv_path = os.environ.get('VIRTUAL_ENV')
print(f"VIRTUAL_ENV: {venv_path}")

expected_site_packages = "/Users/jacobstone/immersio/immysrc/livekit-agents/.venv/lib/python3.13/site-packages"
print(f"Expected site-packages: {expected_site_packages}")
print(f"Site-packages exists: {os.path.exists(expected_site_packages)}")
print(f"Site-packages in sys.path: {expected_site_packages in sys.path}")

print("\n=== LiveKit Package Check ===")
livekit_path = os.path.join(expected_site_packages, "livekit")
print(f"LiveKit package path: {livekit_path}")
print(f"LiveKit package exists: {os.path.exists(livekit_path)}")

if os.path.exists(livekit_path):
    print("LiveKit package contents:")
    try:
        contents = os.listdir(livekit_path)
        for item in contents[:10]:  # Show first 10 items
            print(f"  - {item}")
    except PermissionError:
        print("  Permission denied to list contents")

print("\n=== Import Test ===")
try:
    # Try to add the site-packages to path manually
    if expected_site_packages not in sys.path:
        sys.path.insert(0, expected_site_packages)
        print(f"Added {expected_site_packages} to sys.path")
    
    import livekit
    print(f"✓ Successfully imported livekit from: {livekit.__file__}")
    
    # Try the specific import from the script
    from livekit.agents import JobContext
    print("✓ Successfully imported JobContext")
    
except ImportError as e:
    print(f"✗ Import failed: {e}")
    
    # Check if there are any .pth files that might be interfering
    print("\n=== Checking for .pth files ===")
    for path in sys.path:
        if os.path.isdir(path):
            pth_files = [f for f in os.listdir(path) if f.endswith('.pth')]
            if pth_files:
                print(f"PTH files in {path}: {pth_files}")

print("\n=== Done ===")