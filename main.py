import os

def shutdown(confirm=False):
    """
    Defines a function to shut down the computer.
    Requires confirmation to prevent accidental shutdown.
    """
    if confirm:
        print("Shutting down the system...")
        
        if os.name == 'nt':
            os.system("shutdown /s /t 1")
        
        else:
            os.system("shutdown -h now")
    else:
        print("Shutdown cancelled. Please confirm to proceed.")

shutdown(confirm=True)