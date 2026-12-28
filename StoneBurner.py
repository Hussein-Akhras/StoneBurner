#!/usr/bin/env python3
import cmd, sys
import subprocess, shlex
import os

BASE_DIR = os.path.dirname(os.path.realpath(__file__))


class StoneBurner(cmd.Cmd):
    intro = r"""
 __. ,            .__                
(__ -+- _ ._  _   [__). .._.._  _ ._.
.__) | (_)[ )(/,  [__)(_|[  [ )(/,[  
"""
    prompt = "BurnEF > "

    def do_scan(self, arg):
        """Scan a target: scan <target> [output_file]"""
        args = shlex.split(arg)

        if len(args) not in (1, 2):
            print("Usage: scan <target> [output_file]")
            return

        print(f"[*] Scanning {args[0]}, this may take a while...")

        script = os.path.join(BASE_DIR, "NmapCombo.sh")
        result = subprocess.run(["bash", script, *args])

        if result.returncode != 0:
            print("[!] Scan failed")


    def do_shell(self, arg):
        """Run a shell command: !<command> or shell <command>"""
        if not arg:
            print("Usage: !<command>")
            return
        try:
            subprocess.run(arg, shell=True, executable="/bin/bash")
            
        except KeyboardInterrupt:
            print()




    def do_bash(self, arg):
        """Open an interactive shell (type exit to return)"""
        subprocess.run(["bash"])




    def do_rev(self, arg):
        """Sets up a reverse shell and a lister lhost, port ,file"""
        args = shlex.split(arg)

        if len(args)!=3 :
            print("Usage: Rev <lhost> <lport> <output_file>")
            return


        lhost,lport,output = args

        rv_script = os.path.join(BASE_DIR, "RevShell.sh")

        print("hier kommt die Sonne")

        result = subprocess.run(["bash", rv_script,lhost, lport, output])

        if result.returncode != 0:
            print("[!] Payload generation failed")
            return


    def do_msfl(self, arg):
        """Runs a Listener on msf console"""
        args = shlex.split(arg)

        if len(args)!=2 :
            print("Usage: ms <lhost> <lport>")

        lhost,lport = args

        ls_script = os.path.join(BASE_DIR, "Listener.sh")

        result = subprocess.run(["bash", ls_script,lhost, lport])

        if result.returncode != 0:
            print("[!] Listener failed")
            return
        
    def do_curla(self, arg):
        """Looks for writeable directories using curl"""
        args = shlex.split(arg) 
        if len(args)!=2 :
            print("Please supply a wordlist and an ip ")

        Target,wordlist = args


        script = os.path.join(BASE_DIR,"curla.sh")

        result = subprocess.run(["bash", script, Target,wordlist])

        if result.returncode != 0:
            print("[!] Operation failed")
            return


        



    def do_exit(self, arg):
        """Exit StoneBurner"""
        return True

    def do_EOF(self, arg):
        """Exit on Ctrl+D"""
        print()
        return True

if __name__ == '__main__':
    StoneBurner().cmdloop()

        
