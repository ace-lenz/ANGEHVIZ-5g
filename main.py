#!/usr/bin/env python3
"""ANGEHVIZ EMPIRE v3.3 — Android Entry Point"""
import os, sys, threading, time

# Add the app directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from angehviz import ANGEHVIZEmpire

def start_empire():
    print("[ANGEHVIZ] Starting EMPIRE v3.3 on Android...")
    empire = ANGEHVIZEmpire().start()
    print(f"[ANGEHVIZ] Dashboard: http://localhost:{empire.dashboard.port}")
    print(f"[ANGEHVIZ] SIP: UDP {empire.sip.bind_port}")
    print(f"[ANGEHVIZ] GTP-U: UDP {empire.core.GTPU_PORT}")
    print(f"[ANGEHVIZ] Mesh: UDP {empire.mesh.bind_port}")
    # Keep alive
    while True:
        time.sleep(60)

if __name__ == "__main__":
    start_empire()
