import sys,os; os.environ['TH']='3'; sys.path.insert(0,'cbt'); import act,numpy as np
r=sys.argv[1]; v=act.voice(f'cbt/human/{r}.wav')
T=["In this town, a giant looks in your window every night!","And if he catches you awake... he takes you.","He took my best friend, for one text!","He took the mayor, for a midnight snack!"]
D={}
for s in range(1,5):
    for i,t in enumerate(T):
        D[f'{i}_{s}']=act.say(v,t,seed=s*10+i,temp=.85); np.savez(f'giant/tk_{r}.npz',**D)
    print(r,s,[round(len(D[f"{i}_{s}"])/24000,2) for i in range(4)],flush=True)
