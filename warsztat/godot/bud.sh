cd ~/w/gra
for i in ${@:-postacie schody,ulica bar,biuro,m14 lab,komisariat,sadowa willa,cmentarz}; do a="wnetrza ${i//,/ }"; [ $i = postacie ] && a=postacie
timeout 110 godot --headless --path . testy/uruchom.tscn -- ~/w/narz/buduj.gd $a > /tmp/b_${i:0:20}.log 2>&1 & done; wait
grep -hE "ERROR|at:" /tmp/b_*.log | sort | uniq -c | head -30
sed -i '/^shader_parameter.*= null$/d' scenografia/*/*.tscn postacie/*/*.tscn
