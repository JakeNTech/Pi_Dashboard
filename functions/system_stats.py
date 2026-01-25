import os
import sys
import platform
import math
import shutil
import socket
import requests
import subprocess

try:
    from functions import constants
except:
    import constants

class system_stats():
    def __init__(self):
        self.python_version = sys.version
        self.system_version = platform.platform()
        self.system_name = platform.node()
        self.local_ip = socket.gethostbyname(self.system_name)
        return(None)
    
    # https://stackoverflow.com/questions/5194057/better-way-to-convert-file-sizes-in-python
    def convert_size(size_bytes):
        if size_bytes == 0:
            return "0B"
        size_name = ("B", "KB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB")
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return "%s %s" % (s, size_name[i])
    
    # Take an array of disk paths and check if they are mounted
    def check_mountings(self, mount_paths):
        out = {}
        for this_path in mount_paths:
            is_mounted = os.path.ismount(this_path)
            if(is_mounted == True):
                # Get the usage stats
                this_disk_usage = shutil.disk_usage(this_path)
                out[this_path.split("/")[-1]] = {
                    "mounted": True,
                    "total": self.convert_size(this_disk_usage.total),
                    "used" : self.convert_size(this_disk_usage.used),
                    "free": self.convert_size(this_disk_usage.free)
                }
            else:
                out[this_path.split("/")[-1]] = {
                    "mounted": False
                }
        return(out)
    
    def get_public_ip(self):
        r = requests.get(constants.IP_INFO_URL)
        if (r.status_code == 200):
            out = r.json()
        else:
            out = {
                "ip": "",
                "city": "",
                "region": "",
                "country": "",
                "loc": "",
                "org": "",
                "postal": "",
                "timezone": ""
            }
        return(out)

    def system_temp(self):
        # Check to see if the system is on Linux -> Get the temp if it is
        if(os.name == "posix"):
            with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
                temp = int(f.read())/1000
        else:
            temp = 0
        return(temp)