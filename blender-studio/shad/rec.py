import sys,os; os.environ['TH']='4'; sys.path.insert(0,'cbt'); import act,numpy as np
v=act.voice('cbt/human/default.wav')
T=['In this world, whatever your shadow touches at sunset... you own.','Houses! Ice cream trucks! People!','I am the shortest kid in town. I own a mailbox... and half a duck.','And this is Victor. He owns everything else.']
D={}
for s in range(1,5):
    for i,t in enumerate(T): D[f'{i}_{s}']=act.say(v,t,seed=s*10+i,temp=.85); np.savez('shad/tk_default.npz',**D)
    print(s,[round(len(D[f"{i}_{s}"])/24000,2) for i in range(4)],flush=True)
