"""ext.lua = tools + detail kit + this story's set, then furnish everything"""
import re
s=open('set.lua',encoding='utf-8').read().rstrip(); i=s.rindex('return "'); m=re.search(r'return "([^"]*)"',s[i:])
r=open('../kit/ext.lua',encoding='utf-8').read()+"\n"+open('../kit/detail.lua',encoding='utf-8').read()+"\n"+s[:i]+"\nreturn \""+m[1]+"\"..detailAll()"
c=open('../kit/city_set.lua',encoding='utf-8').read(); k=c.index('local function city(')
r=r.replace(c[k:].strip(),''); assert 'local function city(' not in r; open('ext.lua','w',encoding='utf-8').write(r)
