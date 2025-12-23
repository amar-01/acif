import psutil

def collect_process_metrics():
    return len(list(psutil.process_iter()))
