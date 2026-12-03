import re,sys,glob,os
for f in sorted(glob.glob(sys.argv[1]+'/*.txt')):
    L=open(f).read().split('\n')
    i=next(k for k,l in enumerate(L) if l.startswith('Connected to:'))
    out=['Connected to:', 'Oracle AI Database 26ai Free Release 23.26.4.0.0']
    body=L[i+3:]
    res=[]
    for l in body:
        l=re.sub(r'^(SQL> )+', 'SQL> ', l)
        if l.startswith('SQL> Disconnected'): l='SQL> exit'
        if l.startswith('Version 23'): continue
        if (l.startswith(' Name ') and 'Null?' in l) or re.match(r'^ -{80,}',l) or (len(l)>90 and re.match(r'^ [A-Z_]+ +',l)):
            l=(l[:26].rstrip().ljust(26)+' '+l[85:])[:62]
        res.append(l.rstrip())
    while res and res[-1]=='': res.pop()
    open(f.replace('.txt','.clean.txt'),'w').write('\n'.join(out+res)+'\n')
