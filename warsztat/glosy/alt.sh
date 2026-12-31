# alt.sh proba : nowe podejścia do kwestii z /tmp/zle.txt
export LRU_CACHE_CAPACITY=16 ONEDNN_PRIMITIVE_CACHE_CAPACITY=32 PYTHONWARNINGS=ignore HF_HUB_OFFLINE=1 MALLOC_ARENA_MAX=2 MALLOC_MMAP_THRESHOLD_=262144 MALLOC_TRIM_THRESHOLD_=50000000
cd ~/g/siodmy-stopien/warsztat/glosy; for i in 0 1; do PROBA=$1 /tmp/cb/bin/python lektor.py $i 2 ~/alt$1 $(cat /tmp/zle.txt) > /tmp/a$1$i.log 2>&1 & done; wait; tail -qn1 /tmp/a$1?.log; for i in 0 1; do python3 ~/spr3.py $i 2 ~/alt$1 >/dev/null 2>&1 & done; wait
echo gotowe > ~/alt$1/ok
