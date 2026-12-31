cd /tmp/mh; mkdir -p fin
for n in bar biuro ulica m14 schody lab; do /tmp/bl/v/bin/python r_$n.py 1 34 > l_$n 2>&1; cp rooms/$n.png fin/$n.png; echo "$n $(grep -E '^OK|Error' l_$n)" >> fin/log; done
