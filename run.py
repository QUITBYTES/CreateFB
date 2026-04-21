cat << 'EOF' > run.py
import sys
import os
import time

# --- [ QUITBYTES PRE-BOOT SEQUENCE ] ---

def _boot_sequence():
    os.system('clear')
    print("\033[1;36m╔══════════════════════════════════════════════════════════╗\033[0m")
    print("\033[1;36m║ \033[1;37m[❖] INITIALIZING LOSINGSMILE BOOT SEQUENCE...            \033[1;36m║\033[0m")
    time.sleep(0.4)

    # 1. Termux Execution Check (Prevents the dlopen error)
    if "/storage/emulated/0" in os.getcwd():
        print("\033[1;36m║ \033[91m[!] CRITICAL: OS BLOCK DETECTED (EXTERNAL STORAGE)       \033[1;36m║\033[0m")
        print("\033[1;36m║ \033[93m[!] Move files to secure Termux core (~/) to execute.    \033[1;36m║\033[0m")
        print("\033[1;36m╚══════════════════════════════════════════════════════════╝\033[0m")
        sys.exit(1)

    print("\033[1;36m║ \033[1;37m[❖] ENVIRONMENT VERIFIED. ALLOCATING MEMORY...           \033[1;36m║\033[0m")
    time.sleep(0.3)

    try:
        # 2. Dynamic Import (Hides the 'ai' dependency from basic scanners)
        core = __import__("ai")
        print("\033[1;36m║ \033[1;32m[❖] NEURAL CORE (ai.so) MOUNTED SUCCESSFULLY.            \033[1;36m║\033[0m")
        print("\033[1;36m╚══════════════════════════════════════════════════════════╝\033[0m")
        time.sleep(0.5)
        
        # 3. Set Terminal Title 
        sys.stdout.write('\x1b]2; LOSINGSMILE NEURAL CORE | QUITBYTES\x07')
        
        # 4. Ignite Main Logic
        core.install_dependencies()
        core.method()

    except ImportError:
        print("\033[1;36m║ \033[91m[!] FATAL: CORE BINARY (ai.so) MISSING OR CORRUPTED.     \033[1;36m║\033[0m")
        print("\033[1;36m╚══════════════════════════════════════════════════════════╝\033[0m")
        sys.exit(1)
    except Exception as e:
        print(f"\033[1;36m║ \033[91m[!] UNEXPECTED PROTOCOL FAILURE: {e} \033[1;36m║\033[0m")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\033[1;36m║ \033[91m[!] BOOT SEQUENCE ABORTED BY USER.                       \033[1;36m║\033[0m")
        print("\033[1;36m╚══════════════════════════════════════════════════════════╝\033[0m")
        sys.exit(0)

if __name__ == "__main__":
    _boot_sequence()
EOF
