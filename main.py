import os,re;f,=os.listdir(i:=os.getenv('MAKEFUN_INPUT_DIR','/input'))
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read())))))
