B={'ghost':("In This World You Get Your Own Ghost 👻","funny"),'warm':("In This World Everyone Has A Superpower 🦸❄️","superhero"),'minute':("In This World You Can Give Away Your TIME ⏳💛","superhero"),'wendigo':("Never Answer If Someone Calls Your Name 🦌💀","scary"),
'sun':("In This World The Sun Is A Dragon ☀️🐉","dragon"),'robot':("He Waited 20 Years In The Rain 🤖☔","robot"),'lying':("In This World Lying Makes Your Head BIGGER 🎈","funny"),'phone':("In This World Your Phone Calls The FUTURE 📱🚀","scifi"),'sea':("There's A Door Under The Sea 🌊🚪","ocean"),'knock':("","scary")}
def title(k,head=None):
    t,g=B[k]; t=head or t; n=lambda s:len(s.encode('utf-16-le'))//2
    for h in ['shorts','roblox',g,'robloxstory','viral','inthisworld','fyp','animation','story']:
        if n(t+' #'+h)<=100: t+=' #'+h
    return t
if __name__=='__main__':
    for k in B:
        if B[k][0]: t=title(k); print(k,len(t.encode('utf-16-le'))//2,t)
