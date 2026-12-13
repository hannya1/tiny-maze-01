import os
p='/input/';f,=os.listdir(p);t=open(p+f).read().split()[1:];s=open('/output/'+f[:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);c+=2;g='#'*-(~c)+'##'.join(t[2:r+2])+'#'*-(~c);a={g.index('S')};e=g.index('E');v={*a};d=0
 while a and e not in a:a={q for p in a for q in(p-1,p+1,p-c,p+c)if'#'!=g[q]}-v;v|=a;d+=1
 s.write(f"{d*(e in a)or-1}\n");t=t[r+2:]