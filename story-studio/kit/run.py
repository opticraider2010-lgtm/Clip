import sys,json; from mcp import C,sid
c=C(); S=sid(c)
r=c.call('execute_luau',{'studio_id':S,'datamodel_type':sys.argv[2] if len(sys.argv)>2 else 'Edit','code':open(sys.argv[1],encoding='utf-8').read()},90)['result']; print(r['content'][0]['text'][:1500])
