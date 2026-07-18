import psutil
import time
import subprocess


def get_ram_info():
    vm = psutil.virtual_memory()
    total_gb = vm.total / (1024 ** 3)
    return f"Total RAM:     {total_gb:.2f} GB"

def get_available_ram():
    vm = psutil.virtual_memory()
    available_gb = vm.available / (1024 ** 3)
    return f"Available RAM: {available_gb:.2f} GB"

def get_used_ram():
    vm = psutil.virtual_memory()
    used_gb = vm.used / (1024 ** 3)
    return "Used RAM:      {used_gb:.2f} GB"

def get_ram_usage_percent():
    vm = psutil.virtual_memory()
    return f"RAM Usage:     {vm.percent}%"



def monitor_closed_apps():
    try:
        active_processes = {p.pid: p.info['name'] for p in psutil.process_iter(['name'])}
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        active_processes = {}

    while True:
        try:
            time.sleep(1.0) # Check every 1 second
            
            # Capture current running processes
            current_processes = {}
            for p in psutil.process_iter(['name']):
                try:
                    current_processes[p.pid] = p.info['name']
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue

            # Identify which PIDs existed previously but are missing now
            closed_pids = set(active_processes.keys()) - set(current_processes.keys())

            for pid in closed_pids:
                app_name = active_processes[pid]
                # Filter out background system/python tasks if you only want user apps
                if app_name not in ["py.exe", "python.exe", "python3"]:
                    return (f"\n[ALERT] Last application closed: {app_name} (PID: {pid})")

            # Update the baseline mapping for the next loop cycle
            active_processes = current_processes

        except KeyboardInterrupt:
            return ("\nMonitoring stopped.")
            break


def getwifiprofiles():
    x='netsh wlan show profiles'.split()
    result = subprocess.run(x, capture_output=True, text=True)
    y=result.stdout.split("\n")
    mylist=[]
    for i in y:
        if 'All User' in i:
            nm=i.split(':')[1].strip()
            mylist.append(getwifi(nm))
    return mylist

def getwifi(wname):
    x='netsh wlan show profiles name="'+ wname + '" key=clear'
    x=x.split()
    result = subprocess.run(x, capture_output=True, text=True)
    y=result.stdout.split("\n")
    for i in y:
        if 'Key Content' in i:
            return wname+ ':'+ i.split(':')[1]
    
    
