import psutil

def kill_process(pid: int) -> bool:
    try:
        process = psutil.Process(pid)
        process.terminate()     # Graceful termination
        process.wait(timeout=3)
        return True
    except psutil.NoSuchProcess:
        print("[!] Process does not exist")
        return False
    except psutil.AccessDenied:
        print("[!] Access denied (try running as Administrator)")
        return False
    except Exception as e:
        print("[!] Error:", e)
        return False
