#!/bin/bash
# Usage: ./curl_shell.sh <url> <wordlist> [output_file]

target="$1"
wordlist="$2"
out="${3:-temp2.txt}"

if [ -z "$target" ] || [ -z "$wordlist" ]; then
    echo "Usage: $0 <url> <wordlist> [output_file]"
    exit 1
fi


echo "[*] Running dirb on $target ..."
dirb "$target" "$wordlist" > "$out"


dirs=$(grep '==> DIRECTORY:' "$out" | awk '{print $NF}')

if [ -z "$dirs" ]; then
    echo "[!] No directories found"
    exit 0
fi

# 3. Test each one for write access
echo "[*] Testing directories for write permission ..."
writable=""

for dir in $dirs; do
    testfile="${dir}sb_write_test.txt"
    marker="stoneburner_write_test"

    code=$(curl -s -o /dev/null -w "%{http_code}" -X PUT --data "$marker" "$testfile")

    # confirm by reading it back
    if [ "$code" = "200" ] || [ "$code" = "201" ] || [ "$code" = "204" ]; then
        if curl -s "$testfile" | grep -q "$marker"; then
            echo "[+] WRITABLE: $dir (HTTP $code)"
            writable="$writable $dir"
            curl -s -o /dev/null -X DELETE "$testfile"   # clean up
        fi
    fi
done

# 4. Report
echo ""
if [ -z "$writable" ]; then
    echo "[!] No writable directories found"
else
    echo "[*] Writable directories:"
    for w in $writable; do
        echo "    $w"
    done
fi