"""story8.py folder ... : voice whole stories with voice 8 -> <folder>/raw8.wav (then kit/voice.py raw8.wav 1.0 .6 aligns it)"""
import sys,re,soundfile as sf,v8
# tone per line, chosen from what is being said and who says it (first match wins)
TONE={
'sad':"i've regretted it|bed for a whole week|okay. i will|didn't even look|not in use|nobody picks up|i'm tired|ever asked if i ate|not even me|was crying|lost in the storm|wanted to know|stone children, standing|for sixty years|one percent|told me to wait|flowers were gone|not one of them|can't even swim|light was going out|full of holes|was so scared|wasn't my voice|you're embarrassing|went quiet|she was grey|no name".split('|'),
'sneaky':"about to tell three|last night, i knocked|except my|never wake|the question|dark said|looked at the floor|the whole town.|something strange|never seen|never answer|then i met the dark|it rang once|was getting bigger|only lasts one minute|looked at his screen|something they didn't see".split('|'),
'deep':"what is your name|not the one i called|a thousand years i have|he leaned closer".split('|'),
'scared':"i don't have one|had to wake her up|not me|it was the dog|it was the wind|called for help|white|had nine hours|waves were as high|whole world was panicking|freezing|hiding behind|already pushed|but i turned you off|didn't come".split('|'),
'warm':"dry spot|really sorry|gave her the bread|taught me|took his giant hand|happy birthday|let's look together|took me home|my name is milo|loaf in my bag|told your grandma|thank you|new one|always open the door|tiny light|very nice|starts school|two years to fix|not much|looking for his kid|gave him my coat|gave her my shoes".split('|'),
'dry':"garage|two years|burning the pancakes|carry an umbrella|that's impossible|being busy|dinner at lunch|bus like a hat|was slow|put down her spoon|you have to turn it off|just the kid|nobody remembered".split('|'),
'shout':"went pop|went through the roof|hit the ceiling|turned gold|your moustache|don't go near|tell the truth|it opened|everybody cheered|blocked the sun".split('|'),
'excited':"heads can run|called morning|walking her there|has anybody ever|it rang in every|built it together|looked up at the same|walked out of the sea|dad?|robots that could fly|opened her wings|there was an umbrella|good eye came on|golden door|picked it up|look up|big as a city|knocked over|bird made".split('|')}
def parts(t):
    S=re.findall(r"[^.!?]+[.!?]+",t.strip()); out=[]
    for s in (x.strip() for x in S):
        if out and len(s.split())<3 and len(out[-1].split())<9: out[-1]+=' '+s
        else: out.append(s)
    r=[]
    for i,s in enumerate(out):
        l=s.lower(); r.append((s,'hook' if i==0 else next((m for m,K in TONE.items() if any(k in l for k in K)),None) or ('shout' if s.count('!')>1 else 'excited' if '!' in s else 'ask' if '?' in s else 'plain')))
    return r
if __name__=='__main__':
    for f in sys.argv[1:]:
        p=parts(open(f'../{f}/script.txt',encoding='utf-8').read())
        if f=='--list': continue
        z,sr=v8.tell(p); sf.write(f'../{f}/raw8.wav',z,sr); print(f,len(p),'lines',round(len(z)/sr,1),'s',flush=True)
