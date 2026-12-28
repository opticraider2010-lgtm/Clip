import sys,os; os.environ['TH']='4'; sys.path.insert(0,'cbt'); import act,numpy as np
v=act.voice('cbt/human/default.wav')
T=["In this world, reds and blues hold one giant rope!","And if anybody lets go... both islands fall.","So I eat holding the rope. I sleep holding the rope!","But today... my nose got itchy."]
D={}
for s in range(1,5):
    for i,t in enumerate(T): D[f'{i}_{s}']=act.say(v,t,seed=s*10+i,temp=.85); np.savez('rope/tk_default.npz',**D)
    print(s,[round(len(D[f"{i}_{s}"])/24000,2) for i in range(4)],flush=True)
