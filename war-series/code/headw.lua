-------- VYREX / BOB DAY 4
local function bk2() game.Lighting.ExposureCompensation=.95 end
local function rj(p,yaw,pit,rol,l,r) local c=CF(p+V(0,JB,0))*A(0,rad(yaw),0)*A(pit or 0,0,rol or 0) put("rjet",c) put("rjetL",l or c) put("rjetR",r or c) return c end
local function lamps(e) game.Lighting.ExposureCompensation=e end
local function march(o,t,z,n) for i=1,n do local c=(i-1)%5 soldier(i,o+V((c-2)*4+(math.floor((i-1)/5)%2)*1.4,0,z+math.floor((i-1)/5)*4.6),t) end end
local function hail(t,i) return {ra=2.7+.25*sin(t*9+i),la=-2.7-.2*sin(t*8+i),up=.7*math.abs(sin(t*7+i))} end
local function stand(o,t,z,n,fn) for i=1,n do local c=(i-1)%5 sol(i,o+V((c-2)*4+(i>5 and 1.8 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local function bald(p,yaw,o,f) bob(p,yaw,o,f) put("bstache",CF(0,-300,0)) end
local function rmo(cf,s,no) rk(cf,s) if not no then F.bstache:ScaleTo(1.5*s) put("bstache",cf*CF(0,2.27*s,-.98*s)) end end
local function sc4(p,z) F.score4:ScaleTo(z or 1) put("score4",CF(p)*A(0,.04*sin(NOW*2),0)) end
local function stat(p,q,sq) F.plin:ScaleTo(1) put("plin",CF(p)) put("stat",CF(p+V(0,3.4-3.1*(q or 0),-3.6*(q or 0)))*A(-1.5*(q or 0),0,.1*(q or 0))) end
local function pilot(c,o,f) dic((c*CF(0,1,.4)).Position,0,o,f) end
local DK=SB+V(0,0,-5)
local function desk() F.desk:ScaleTo(.64) put("desk",CF(DK)) end
