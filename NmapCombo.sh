#!/bin/bash

out="${2:-$1_comboscan.txt}"

echo "" >> "$out"
echo "============================" >> "$out"
echo "Port And Version Detection" >> "$out"
echo "============================" >> "$out"
echo "" >> "$out"

nmap -sV -sC "$1" >> "$out"

echo "" >> "$out"
echo "============================" >> "$out"
echo "All Ports" >> "$out"
echo "============================" >> "$out"
echo "" >> "$out"

nmap -p- "$1" >> "$out"


echo "" >> "$out"
echo "============================" >> "$out"
echo "Vulnerabilities" >> "$out"
echo "============================" >> "$out"
echo "" >> "$out"

nmap --script vuln "$1" >> "$out"

echo "Results saved to $out"

cat $out