local shots={} local H0,P0,L0,K0=V(500,300,0),V(700,300,0),V(900,300,0),V(1100,300,0) local MS=.8
local function N(q,f,e,dim) local t0=type(q)=="number" and q or at(q) shots[#shots+1]={t0-.05,function(t,k,u) env(e or "night",dim) f(t,k,u) end} return t0 end
local function knock(k,a) local q=0 for i=0,2 do local d=k-(a+i*.3) if d>=0 and d<.18 then q=sin(d/.18*pi) end end return q end
local function yap(t,r) t=math.floor(t/.075)*.075 for i=1,#WL do local x=WL[i] if x[1]>t+.03 then break end if t<x[2]+.05 then local q=x[3] local c=q:sub(math.clamp(1+math.floor((t-x[1])/math.max(.05,x[2]-x[1])*#q),1,#q),-1):match("[aeiouymbpw]") if not c then return "talk2" end return (c=="a" and "talkw") or ((c=="e" or c=="i" or c=="y") and "talke") or ((c=="m" or c=="b" or c=="p") and "smile") or "talk" end end return r and "smile" or "talk2" end
local function leaves(o,t) for i=1,22 do local x=sin(i*12.99)*14 put("leaf"..i,CF(o+V(x+1.6*sin(t*1.3+i),11-((t*1.7+i*.77)%12),-2-(i%9)*2.2))*A(t*2+i,t*1.6+i,0)) end end
local function conf(o,t) for i=1,40 do put("conf"..i,CF(o+V(sin(i*12.99)*7+.4*sin(t*3+i),12-((t*4+i*.61)%11),1+(i%7)*.9))*A(t*4+i,t*3+i,0)) end end
