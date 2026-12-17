#!/bin/bash
# usage: tree_rss.sh <pid>  -> prints per-process RSS (MB) and total for the process tree
root=$1
pids=$(pstree -p $root | grep -o '([0-9]\+)' | tr -d '()' | sort -u)
tot=0
for p in $pids; do r=$(ps -o rss= -p $p 2>/dev/null); [ -z "$r" ] && continue; c=$(ps -o comm= -p $p); [ "$c" = bash ] && continue; tot=$((tot+r)); printf "%8d MB  %s %s\n" $((r/1024)) $p "$c"; done
echo "TOTAL $((tot/1024)) MB"
