import argparse

from banner import show_banner
from recon import host_discovery
from scanner import scan_ports


# Argument parser
parse = argparse.ArgumentParser(
    description="AutoReconTool - Automated Recon Scanner"
)

parse.add_argument("-ip", required=True, help="Target IP or Domain")
parse.add_argument("-sp", type=int, default=1, help="Start Port")
parse.add_argument("-ep", type=int, default=100, help="End Port")

args = parse.parse_args()

show_banner()

target = args.ip
start_port = args.sp
end_port = args.ep

if host_discovery(target):
    scan_ports(target, start_port, end_port)
