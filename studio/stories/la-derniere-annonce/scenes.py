from lib import *
def stars(c,n,ymax,seed,a=.6):
    r=np.random.default_rng(seed)
    for _ in range(n): c.new_path();c.set_source_rgba(*h("cfd8ea",r.uniform(.15,a)));c.arc(r.uniform(-90,2010),r.uniform(-50,ymax),r.uniform(.8,2.2),0,7);c.fill()
def ridge(c,pts,k):
    c.new_path();c.set_source_rgba(*h(k));c.move_to(-100,1200);c.line_to(-100,pts[0][1])
    x0,y0=-100,pts[0][1]
    for x,y in pts[1:]:
        m=(x0+x)/2;c.curve_to(m,y0,m,y,x,y);x0,y0=x,y
    c.line_to(2050,1200);c.close_path();c.fill()
def baobab(c,x,y,s,k,leaf=False,seed=1):
    r=np.random.default_rng(seed);c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.set_source_rgba(*h(k))
    c.move_to(-70,0);c.curve_to(-45,-40,-52,-140,-44,-210);c.line_to(44,-210);c.curve_to(52,-140,45,-40,70,0);c.close_path();c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND)
    def br(x,y,a,l,w,d):
        x1,y1=x+l*math.cos(a),y+l*math.sin(a);c.set_line_width(w);c.move_to(x,y);c.curve_to(x+l*.4*math.cos(a-.25),y+l*.4*math.sin(a-.25),x+l*.7*math.cos(a),y+l*.7*math.sin(a),x1,y1);c.stroke()
        if d:
            for q in(-.5,.05,.55): br(x1,y1,a+q+r.uniform(-.15,.15),l*r.uniform(.55,.72),w*.55,d-1)
    for i,a in enumerate((-2.75,-2.2,-1.75,-1.3,-.9,-.4)): br(-34+i*13.6,-200,a,95,24,3)
    c.restore()
def person(c,x,y,s,k,kind=0,rim=None):
    """standing figure, feet at y, height ~s"""
    c.save();c.translate(x,y);c.scale(s/200,s/200);c.new_path()
    def body(k,a=1):
        c.set_source_rgba(*h(k,a));c.new_path()
        if kind==3: # walking man
            c.move_to(-26,-160);c.curve_to(-34,-110,-26,-85,-24,-75);c.line_to(-34,0);c.line_to(-16,0);c.line_to(0,-66);c.line_to(20,0);c.line_to(38,0);c.line_to(24,-80);c.curve_to(30,-120,30,-150,22,-160)
        else: # robe
            w=44 if kind!=2 else 36
            c.move_to(-14,-164);c.curve_to(-34,-160,-36,-140,-40,-90);c.curve_to(-42,-50,-w,-20,-w,0);c.line_to(w,0);c.curve_to(w,-20,42,-50,40,-90);c.curve_to(36,-140,34,-160,14,-164)
        c.close_path();c.fill();c.arc(0,-182,15,0,7);c.fill();rect(c,-6,-172,12,12,k,a)
        if kind==2: c.new_path();c.set_source_rgba(*h(k,a));c.save();c.translate(0,-190);c.scale(1,.72);c.arc(0,0,22,0,7);c.restore();c.fill() # headwrap
        if kind==1: poly(c,[(-38,-184),(-14,-192),(-9,-208),(9,-208),(14,-192),(38,-184)],k,a) # straw hat
    if rim: c.save();c.translate(-3,-1);body(rim,.8);c.restore()
    body(k);c.restore()
def box(c,x,y,w,hh,k,win=None,l=None,roof=None):
    rect(c,x,y-hh,w,hh,k);rect(c,x-6,y-hh-8,w+12,10,roof or k)
    if win:
        dx=x+w*.18;rect(c,dx,y-hh*.55,w*.2,hh*.55,win);rect(c,x+w*.6,y-hh*.6,w*.2,hh*.25,win)
        if l: glow(l,dx+w*.1,y-hh*.25,hh*1.1,"e09a3c",.6);glow(l,dx+w*.1,y+6,hh*.8,"d08a3a",.35,.3)
def dam(c,k,x0,x1,top,bot,rib,broken=False):
    poly(c,[(x0,top),(x1,top),(x1-50,bot),(x0+50,bot)],k);rect(c,x0-10,top-10,x1-x0+20,14,rib)
    for i in range(1,12):
        x=x0+(x1-x0)*i/12;xm=x+(x-(x0+x1)/2)*-100/(x1-x0);poly(c,[(x-4,top),(x+4,top),(xm+6,bot),(xm-6,bot)],rib,.8)
def mast(c,x,y,hh,k):
    c.new_path();c.set_source_rgba(*h(k));c.set_line_width(4)
    for d in(-1,1): c.move_to(x+d*22,y);c.line_to(x+d*3,y-hh);c.stroke()
    c.set_line_width(2);n=12
    for i in range(n):
        a=22-19*i/n;b=22-19*(i+1)/n;s=1 if i%2 else -1;c.move_to(x-s*a,y-hh*i/n);c.line_to(x+s*b,y-hh*(i+1)/n);c.stroke()
    c.set_line_width(3);c.move_to(x,y-hh);c.line_to(x,y-hh-50);c.stroke()
def town():
    s,c=surf();ls,l=surf();lin(c,0,0,0,800,(0,"070a18"),(.6,"1c2440"),(1,"4a3a48"));c.paint();stars(c,260,430,2)
    c.set_source_rgba(*h("e8e0c4"));c.arc(380,170,44,0,7);c.fill();glow(l,380,170,330,"a8b4d8",.5)
    ridge(c,[(-100,420),(300,360),(620,430),(760,560),(1240,560),(1400,400),(1700,330),(2050,400)],"141a2c")
    dam(c,"3c4560",690,1330,400,610,"566080")
    for i in range(5): glow(l,740+i*135,392,46,"ffd890",.9)
    ridge(c,[(-100,560),(400,600),(900,640),(1400,610),(2050,560)],"0e1220")
    r=np.random.default_rng(4)
    for row,(y,sz,k) in enumerate(((670,64,"171a28"),(740,88,"12141f"))):
        x=-80
        while x<2000:
            w=sz*r.uniform(1.2,2);hh=sz*r.uniform(.8,1.2)
            if not 830<x+w/2<1090 or row==0: box(c,x,y,w,hh,k,"d8903a" if r.random()<.55 else "05060c",l if True else None) if r.random()<.6 else box(c,x,y,w,hh,k,"05060c")
            x+=w+r.uniform(6,30)
    mast(c,1500,680,430,"0a0c14");glow(l,1500,202,90,"ff3020",1);c.set_source_rgba(*h("ff6040"));c.new_path();c.arc(1500,202,6,0,7);c.fill()
    lin(c,0,740,0,1190,(0,"1b2338"),(1,"05070d"));c.rectangle(-100,740,2200,460);c.fill()
    for i in range(70): rect(c,r.uniform(-90,1900),750+r.random()**1.4*300,r.uniform(40,200),2,"6a7698",.25)
    glow(l,960,790,700,"c08048",.25,.12)
    # pirogue with fisher
    c.new_path();c.set_source_rgba(*h("04050a"));c.move_to(560,806);c.curve_to(640,838,860,838,950,800);c.curve_to(870,858,650,862,560,806);c.fill();person(c,850,826,120,"04050a",3)
    c.set_line_width(4);c.set_source_rgba(*h("04050a"));c.move_to(880,700);c.line_to(905,880);c.stroke()
    return s,ls
def studio():
    s,c=surf();ls,l=surf();lin(c,0,0,0,800,(0,"10181c"),(1,"24343a"));c.paint();r=np.random.default_rng(3)
    for y in range(-54,760,60):
        for x in range(-100,2050,60): rect(c,x+3,y+3,54,54,"2c3f45" if (x//60+y//60)%2 else "27383e",.6)
    # window
    rect(c,170,130,380,400,"0a0f12");lin(c,0,150,0,520,(0,"0a1226"),(1,"24304a"));c.rectangle(190,150,340,360);c.fill()
    c.save();c.rectangle(190,150,340,360);c.clip();baobab(c,390,560,1.0,"060a14",seed=3)
    for i in range(60): 
        x=r.uniform(190,530);y=r.uniform(150,480);c.set_line_width(1.5);c.set_source_rgba(*h("8aa0c0",.35));c.move_to(x,y);c.line_to(x-5,y+38);c.stroke()
    c.restore();rect(c,355,150,10,360,"0a0f12");rect(c,190,320,340,10,"0a0f12")
    # on air lamp
    rect(c,850,96,300,100,"0a0808");rect(c,862,108,276,76,"b8281c");text(c,"ANTENNE",1000,162,44,"ffe0c8");glow(l,1000,146,420,"ff3018",.75)
    # clock 21:55
    c.new_path();c.set_source_rgba(*h("0a0808"));c.arc(1420,190,98,0,7);c.fill();c.set_source_rgba(*h("d2c8a8"));c.arc(1420,190,86,0,7);c.fill()
    for i in range(12): c.save();c.translate(1420,190);c.rotate(i*math.pi/6);rect(c,-2,-80,4,12,"1a1612");c.restore()
    for a,L,w in((math.radians(297.5),48,8),(math.radians(330),70,5)): c.save();c.translate(1420,190);c.rotate(a);rect(c,-w/2,-L,w,L+8,"1a1612");c.restore()
    # shelf with tapes
    rect(c,1280,470,620,14,"3a2a1c")
    x=1300
    while x<1870: w=r.uniform(16,32);hh=r.uniform(90,130);rect(c,x,470-hh,w,hh,("6a3a2a","3a5a5a","7a6a42","4a3a5a")[r.integers(4)]);rect(c,x+3,470-hh*.7,w-6,12,"d8caa0",.7);x+=w+3
    # table
    lin(c,0,740,0,1140,(0,"5a3a22"),(.1,"33200f"),(1,"0c0704"));c.rectangle(-100,740,2200,460);c.fill();rect(c,-100,734,2200,12,"8a5c34")
    # radio console
    rect(c,1180,560,560,180,"14181a");rect(c,1192,572,536,156,"3a4548")
    for i in range(2):
        rect(c,1220+i*150,590,130,70,"e8d8a0");c.save();c.translate(1285+i*150,655);c.rotate(-.5+i*.7);rect(c,-1.5,-56,3,56,"501010");c.restore();glow(l,1285+i*150,625,130,"e8c060",.5)
    for i in range(6): c.new_path();c.set_source_rgba(*h("0c0f10"));c.arc(1545+(i%3)*62,612+(i//3)*66,21,0,7);c.fill();c.save();c.translate(1545+(i%3)*62,612+(i//3)*66);c.rotate(i*1.1);rect(c,-2,-19,4,14,"d8d0b8");c.restore()
    for i in range(8): rect(c,1222+i*36,676,8,42,"14181a");rect(c,1214+i*36,684+(i*7)%22,24,10,"b04030")
    # microphone
    rect(c,890,716,170,22,"101214");rect(c,968,520,12,200,"8a9094")
    c.new_path();c.set_source_rgba(*h("1a1e20"));c.set_line_width(12);c.arc(974,440,86,.2,math.pi-.2);c.stroke()
    c.save();c.translate(974,410);c.new_path();c.set_source_rgba(*h("a8b0b2"));c.arc(0,-50,56,math.pi,0);c.arc(0,50,56,0,math.pi);c.close_path();c.fill()
    for y in range(-90,20,14): rect(c,-54,y,108,5,"3a4246",.9)
    rect(c,-56,20,112,14,"2a3032");rect(c,-20,48,40,8,"2a3032");c.restore()
    # papers + lamp
    for i,(x,a) in enumerate(((600,-.1),(660,.06),(630,-.02))): c.save();c.translate(x,745);c.rotate(a*.4);poly(c,[(-110,0),(100,0),(130,44),(-140,44)],("c8bc98","d8ccA8","e8dcba")[i]);[rect(c,-90,10+j*9,170,2,"6a5e48",.7) for j in range(3)];c.restore()
    rect(c,404,490,10,250,"8a7a50");poly(c,[(360,420),(458,420),(510,510),(308,510)],"d89a40");rect(c,350,730,120,12,"6a5c38")
    glow(l,410,520,560,"e8a850",.8);glow(l,600,760,460,"e0a04c",.45,.3)
    return s,ls
def visitor():
    s,c=surf();ls,l=surf();lin(c,0,0,0,800,(0,"0c1214"),(1,"1e2c30"));c.paint()
    for y in range(-54,820,60):
        for x in range(-100,2050,60): rect(c,x+3,y+3,54,54,"22323a",.35)
    # doorway outside
    rect(c,620,60,680,780,"080606");lin(c,0,90,0,830,(0,"0a1228"),(.7,"31415f"),(1,"1a2236"));c.rectangle(650,90,620,740);c.fill()
    c.save();c.rectangle(650,90,620,740);c.clip();glow(c,960,430,420,"6a82ac",.6);baobab(c,1210,660,1.3,"0c1222",seed=5);ridge(c,[(-100,650),(700,640),(1000,655),(1300,640),(2050,640)],"0c1220")
    r=np.random.default_rng(9)
    for i in range(140): x=r.uniform(650,1290);y=r.uniform(80,800);c.new_path();c.set_line_width(1.6);c.set_source_rgba(*h("a8bcdc",.3));c.move_to(x,y);c.line_to(x-6,y+46);c.stroke()
    c.restore()
    # floor
    lin(c,0,820,0,1190,(0,"2a3030"),(1,"0a0c0c"));c.rectangle(-100,820,2200,380);c.fill();rect(c,620,812,680,16,"4a3a2a")
    # open door leaf
    poly(c,[(1300,60),(1480,20),(1480,900),(1300,828)],"3a2a1c");poly(c,[(1330,130),(1450,108),(1450,420),(1330,410)],"2a1c12");poly(c,[(1330,470),(1450,484),(1450,820),(1330,770)],"2a1c12");c.new_path();c.set_source_rgba(*h("b08a45"));c.arc(1325,450,9,0,7);c.fill()
    # old man: robe
    c.new_path();c.set_source_rgba(*h("5a7298"))
    def robe():
        c.new_path();c.move_to(905,300);c.curve_to(830,318,800,360,780,470);c.curve_to(760,570,770,700,790,812);c.line_to(1130,812);c.curve_to(1150,700,1160,570,1140,470);c.curve_to(1120,360,1090,318,1015,300);c.close_path()
    robe();c.fill();c.save();c.translate(5,6);lin(c,780,0,1140,0,(0,"2a4470"),(.5,"1c3258"),(1,"101e3a"));robe();c.fill();c.restore()
    for x0,x1 in((880,850),(930,920),(990,1005),(1045,1075)): c.new_path();c.set_line_width(5);c.set_source_rgba(*h("0c1830",.8));c.move_to(x0,430);c.curve_to(x0-6,560,x1,680,x1,806);c.stroke()
    c.new_path();c.set_source_rgba(*h("b8a060",.8));c.set_line_width(4);c.arc(960,312,52,.2,math.pi-.2);c.stroke()
    rect(c,934,262,52,54,"2a1a12");c.save();c.translate(960,236);c.scale(.78,1);c.new_path();lin(c,0,-60,0,62,(0,"0a0706"),(.55,"1c110c"),(1,"4a3022"));c.arc(0,0,64,0,7);c.fill();c.restore()
    c.new_path();c.set_source_rgba(*h("4a3022"));c.move_to(954,226);c.line_to(949,256);c.line_to(971,256);c.line_to(966,226);c.close_path();c.fill()
    c.new_path();c.set_source_rgba(*h("8c8c86"));c.move_to(911,244);c.curve_to(908,290,928,338,960,346);c.curve_to(992,338,1012,290,1009,244);c.curve_to(1000,266,984,264,960,263);c.curve_to(936,264,920,266,911,244);c.close_path();c.fill()
    c.set_source_rgba(*h("5c5c58"));c.set_line_width(2.5)
    for q in range(-3,4): c.new_path();c.move_to(960+q*11,276);c.curve_to(960+q*10,300,960+q*7,320,960+q*4,336);c.stroke()
    c.new_path();c.set_source_rgba(*h("2c1b13"));c.set_line_width(3);c.move_to(944,275);c.curve_to(955,279,965,279,976,275);c.stroke()
    # hat
    c.save();c.translate(960,204);c.scale(1,.2);c.new_path();c.set_source_rgba(*h("8a7440"));c.arc(0,0,140,0,7);c.fill();c.restore();poly(c,[(892,204),(920,120),(1000,120),(1028,204)],"a08a50");rect(c,898,182,124,16,"4a3820")
    c.save();c.translate(960,212);c.scale(1,.14);c.new_path();c.set_source_rgba(*h("3a2e18"));c.arc(0,0,128,0,math.pi);c.fill();c.restore()
    # sleeve, hand, paper
    c.new_path();c.set_source_rgba(*h("34507e"));c.move_to(830,380);c.curve_to(780,450,760,500,752,540);c.line_to(850,580);c.curve_to(880,530,900,470,900,430);c.close_path();c.fill()
    c.new_path();c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(30);c.set_source_rgba(*h("4a3022"));c.move_to(806,556);c.line_to(792,584);c.stroke()
    poly(c,[(690,560),(790,544),(806,634),(706,652)],"d8d4b8");poly(c,[(690,560),(790,544),(797,588),(698,606)],"c2bea2");c.set_source_rgba(*h("4a3022"));c.set_line_width(11);c.new_path();c.move_to(800,580);c.line_to(764,590);c.stroke()
    c.set_line_cap(C.LINE_CAP_BUTT)
    for x,y,z in((700,664,9),(730,690,12),(842,610,11),(1132,560,9),(1138,640,12),(770,740,10)): c.new_path();c.set_source_rgba(*h("a8c8e0",.85));c.arc(x,y,z*.45,0,math.pi);c.line_to(x,y-z*1.5);c.close_path();c.fill()
    # puddle
    c.save();c.translate(960,838);c.scale(1,.1);c.new_path();c.set_source_rgba(*h("6a88a8"));c.arc(0,0,330,0,7);c.fill();c.set_source_rgba(*h("2a3c58"));c.arc(0,20,312,0,7);c.fill();c.restore()
    glow(l,960,330,520,"5a78a8",.3);glow(l,250,500,620,"e0a04c",.4)
    return s,ls
def archive():
    s,c=surf();ls,l=surf();lin(c,0,0,0,1100,(0,"1c120c"),(1,"3a2616"));c.paint()
    for y in range(-50,1150,140): rect(c,-100,y,2200,4,"000000",.4)
    def label(t,x,y,z,k="2a1c14",it=True): text(c,t,x,y,z,k,.9,it=it)
    def river(k,w,y0=-320,y1=330):
        c.new_path();c.set_source_rgba(*h(k));c.set_line_width(w);c.move_to(-90,y0);c.curve_to(130,-200,-150,-60,10,60);c.curve_to(120,160,-40,240,60,y1);c.stroke()
    def contours():
        c.set_line_width(2);c.set_source_rgba(*h("8a6a40",.5))
        for sd in(-1,1):
            for i in range(5): c.new_path();c.move_to(sd*(170+i*48),-320);c.curve_to(sd*(110+i*50),-120,sd*(230+i*42),40,sd*(150+i*50),330);c.stroke()
    # new map
    c.save();c.translate(440,380);c.rotate(-.05);rect(c,-388,-338,792,700,"000000",.5);rect(c,-400,-350,790,700,"d4d0bc");contours();river("4a7ea8",14)
    c.new_path();c.set_source_rgba(*h("4a7ea8"));c.move_to(-90,-350);c.curve_to(-270,-270,-230,-90,-120,20);c.curve_to(-60,70,60,70,110,10);c.curve_to(220,-90,210,-270,60,-350);c.close_path();c.fill()
    label("Lac",0,-130,54,"e8f0f4");rect(c,-60,44,150,14,"3a2a20");label("Barrage",190,66,28);c.new_path();c.set_source_rgba(*h("a83020"));c.arc(40,240,11,0,7);c.fill();label("Tambaro",-90,252,36);c.restore()
    # old map
    c.save();c.translate(1330,370);c.rotate(.04);rect(c,-408,-328,840,700,"000000",.55);rect(c,-420,-340,840,690,"c8ab74")
    for x in(-140,140): rect(c,x,-340,3,690,"6a4c28",.5)
    rect(c,-420,0,840,3,"6a4c28",.5);contours();river("5a7a80",10)
    r=np.random.default_rng(5);n=0
    while n<40:
        x=r.uniform(-150,200);y=r.uniform(-250,-70)
        if abs(x+20)<34: continue
        rect(c,x,y,11,11,"4a2414");n+=1
    label("Kélékoro",262,46,56,"3a140c");c.new_path();c.set_source_rgba(*h("a83020",.85));c.set_line_width(6);c.save();c.translate(25,-170);c.scale(1.35,.82);c.arc(0,0,190,0,7);c.restore();c.stroke()
    label("Tambaro",150,234,34);c.new_path();c.set_source_rgba(*h("4a2414"));c.arc(46,222,9,0,7);c.fill()
    label("1962",330,-290,34);c.restore()
    # logbook page overlapping
    c.save();c.translate(905,665);c.rotate(-.02);rect(c,-330,-118,680,330,"000000",.6);rect(c,-340,-130,680,330,"e2d6b4")
    for i in range(6): rect(c,-310,-52+i*44,620,2,"8a7a58",.5)
    text(c,"août 1987",-300,-76,36,"2a1c14",.9,it=True,center=False);text(c,"22 h 02   Avis d'évacuation, Kélékoro",-300,-16,34,"2a1c14",.95,it=True,center=False);text(c,"Reçu trop tard. Non lu.",-300,44,42,"9a2014",1,it=True,center=False);c.restore()
    glow(l,1000,380,1000,"e0a04c",.42);return s,ls
def lake():
    s,c=surf();ls,l=surf();lin(c,0,0,0,560,(0,"04070f"),(1,"1c2f44"));c.paint();stars(c,300,380,8)
    ridge(c,[(-100,300),(250,250),(600,360),(1000,400),(1500,330),(1800,240),(2050,290)],"101c2a");ridge(c,[(-100,380),(400,400),(960,430),(1500,400),(2050,360)],"0a131e")
    lin(c,0,430,0,1190,(0,"24425a"),(.25,"102a3c"),(1,"030a12"));c.rectangle(-100,430,2200,770);c.fill();r=np.random.default_rng(6)
    # drowned houses with lights
    P=[]
    for row,(y,z,n) in enumerate(((520,26,14),(590,38,12),(680,54,9),(790,74,5))):
        for i in range(n): a=300 if row<2 else 560;P.append((a+(i+.5+r.uniform(-.22,.22))*(1880-a)/n,y+r.uniform(-14,14),z))
    for x,y,z in P:
        poly(c,[(x-z,y),(x-z*.9,y-z*.7),(x+z*.9,y-z*.7),(x+z,y)],"0a2230",.9);poly(c,[(x-z*1.2,y-z*.65),(x,y-z*1.4),(x+z*1.2,y-z*.65)],"0c2a38",.9);rect(c,x-z*.16,y-z*.5,z*.32,z*.5,"c8d070",.9);glow(l,x,y-z*.2,z*2.7,"a8d878",.75,.8)
    for i in range(170): y=440+r.random()**1.5*480;rect(c,r.uniform(-90,1900),y,r.uniform(30,60+(y-400)*.4),2,"8ab8d0",.2)
    # baobab crown emerging
    c.save();c.rectangle(-100,-60,2200,560);c.clip();baobab(c,1000,650,1.0,"03070c",seed=11);c.restore()
    c.save();c.translate(1000,500);c.scale(1,.12);c.new_path();c.set_source_rgba(*h("8ab8d0",.4));c.set_line_width(5);c.arc(0,0,110,0,7);c.stroke();c.arc(0,0,190,0,7);c.stroke();c.restore()
    # bank, woman with radio
    c.new_path();c.set_source_rgba(*h("02050a"));c.move_to(-100,700);c.curve_to(150,690,330,760,470,900);c.line_to(560,1200);c.line_to(-100,1200);c.close_path();c.fill()
    person(c,190,745,300,"02050a",2,"5a8098");rect(c,250,716,76,46,"0a0c10");rect(c,258,724,34,30,"4a4030");glow(l,307,736,60,"ffb050",1);c.set_line_width(3);c.set_source_rgba(*h("5a6068"));c.new_path();c.move_to(317,716);c.line_to(357,634);c.stroke()
    return s,ls
def notice():
    s,c=surf();ls,l=surf();lin(c,0,0,0,1100,(0,"1a0f08"),(1,"3c2412"));c.paint()
    for y in range(-50,1150,150): rect(c,-100,y,2200,4,"000000",.4)
    c.save();c.translate(930,400);c.rotate(-.035);rect(c,-498,-388,1030,840,"000000",.5);lin(c,0,-400,0,430,(0,"dcd6bc"),(1,"b8b498"));c.rectangle(-515,-400,1030,830);c.fill()
    for x in(0,): rect(c,x-2,-400,4,830,"8a866c",.6)
    rect(c,-515,0,1030,4,"8a866c",.6)
    r=np.random.default_rng(3)
    for i in range(16): glow(c,r.uniform(-480,480),r.uniform(-370,400),r.uniform(40,140),"7a8a90",.3)
    text(c,"AVIS D'ÉVACUATION",0,-290,70,"1a1a2c",.95)
    text(c,"Tambaro",0,-160,120,"1a1a2c",1,it=True);text(c,"lundi 24 août",0,-80,50,"1a1a2c",.9,it=True)
    for i,t in enumerate(("Que tous quittent leurs maisons","et gagnent les hauteurs.","L'eau arrive cette nuit.")): text(c,t,0,30+i*76,54,"1a1a2c",.88,it=True)
    for i in range(26): # running ink
        x=r.uniform(-400,400);y=r.choice([-150,40,115,190,-285]);lin(c,0,y,0,y+90,(0,"2a2c48"),(1,"b8b49a"));c.save();c.new_path();c.rectangle(x,y,3,r.uniform(20,70));c.clip();c.paint_with_alpha(.45);c.restore()
    c.restore()
    # finger from the right pointing under Tambaro
    c.new_path();c.set_source_rgba(*h("2c1a12"));c.move_to(1172,268);c.curve_to(1150,262,1148,236,1174,232);c.line_to(1370,206);c.curve_to(1440,180,1560,170,1640,190);c.line_to(1660,400);c.curve_to(1560,420,1440,410,1400,370);c.curve_to(1370,330,1370,290,1360,262);c.close_path();c.fill()
    c.set_source_rgba(*h("8a6a58"));c.save();c.translate(1170,247);c.scale(1.6,1);c.new_path();c.arc(0,0,10,0,7);c.restore();c.fill()
    c.set_source_rgba(*h("140a06",.9));c.set_line_width(5)
    for y in(300,345): c.new_path();c.move_to(1392,y-10);c.curve_to(1450,y-20,1500,y-12,1540,y);c.stroke()
    lin(c,1580,0,2050,0,(0,"2c4878"),(1,"101e3a"));poly(c,[(1590,140),(2100,60),(2100,620),(1610,450)]);c.new_path();c.set_line_width(5);c.set_source_rgba(*h("0c1830",.8))
    for y in(230,320,400): c.move_to(1640,y);c.line_to(2060,y+20+(y-300)*.4);c.stroke()
    for x,y,z in((1178,300,13),(1230,520,16),(1430,440,13),(1630,500,16),(1040,560,12),(700,610,14),(610,200,11),(1690,560,12)): c.save();c.translate(x,y);c.new_path();c.set_source_rgba(*h("5a6a70",.55));c.arc(0,0,z,0,7);c.fill();c.set_source_rgba(*h("f0f8ff",.9));c.arc(-z*.3,-z*.3,z*.25,0,7);c.fill();c.restore()
    glow(l,700,300,900,"e8b060",.38);glow(l,60,100,420,"ff3018",.45);return s,ls
def climb():
    s,c=surf();ls,l=surf();lin(c,0,0,0,800,(0,"05080f"),(1,"25324a"));c.paint();r=np.random.default_rng(12)
    ridge(c,[(-100,300),(300,260),(560,380),(1000,420),(1300,300),(2050,220)],"101828")
    # broken dam
    dam(c,"3a4662",230,900,330,625,"4e5c7c")
    poly(c,[(440,310),(500,350),(480,400),(520,450),(500,640),(730,640),(700,460),(745,420),(715,360),(760,310)],"0e1626")
    lin(c,0,340,0,640,(0,"a8c0d0"),(1,"6a8aa4"));c.new_path();c.move_to(496,370);c.curve_to(560,350,650,352,716,368);c.curve_to(740,470,800,560,960,650);c.line_to(260,650);c.curve_to(420,560,490,470,496,370);c.fill()
    for i in range(40): x=r.uniform(505,705);d=(x-605);c.new_path();c.set_line_width(r.uniform(1,4));c.set_source_rgba(*h("e8f4ff",.4));c.move_to(x,362);c.curve_to(x,460,605+d*1.4,540,605+d*r.uniform(2,3.2),645);c.stroke()
    # flood
    lin(c,0,600,0,1190,(0,"4a6680"),(.3,"1e3448"),(1,"060e16"));c.rectangle(-100,610,2200,590);c.fill()
    for i in range(24): glow(c,r.uniform(230,1000),r.uniform(612,650),r.uniform(20,60),"c8dce8",.6,.6)
    for i in range(130): y=640+r.random()**1.3*330;rect(c,r.uniform(-90,1300),y,r.uniform(30,140),r.uniform(2,4),"b0ccdc",.28)
    for x,w,k in((120,120,0),(300,90,1),(760,130,0),(880,80,1)): poly(c,[(x,740+k*26),(x+10,712+k*26),(x+w,706+k*26),(x+w+8,740+k*26)],"0a1018")
    mast(c,560,790,300,"0a0e16");rect(c,500,776,130,20,"2c4860");glow(l,560,440,80,"ff3020",1)
    # hill
    c.new_path();lin(c,900,200,1700,1000,(0,"131c28"),(1,"05080c"));c.move_to(860,1200);c.curve_to(1000,820,1240,700,1430,520);c.curve_to(1580,380,1800,290,2100,260);c.line_to(2100,1200);c.close_path();c.fill()
    def path(t): # winding line up the hill
        return 1130+720*t+60*math.sin(t*9),850-500*t+26*math.sin(t*7+1)
    for i in range(44):
        t=1-i/43;x,y=path(t);x+=r.uniform(-12,12);z=52+92*(1-t);person(c,x,y,z,"020408",int(r.choice([0,2,3])),"4a5e78")
        if i%2==0: glow(l,x+z*.25,y-z*.45,z*.95,"ffb050",.95);c.new_path();c.set_source_rgba(*h("ffd890"));c.arc(x+z*.25,y-z*.45,z*.05,0,7);c.fill()
    return s,ls
def dawn():
    s,c=surf();ls,l=surf();lin(c,0,0,0,760,(0,"2a3450"),(.5,"8a6a70"),(1,"e0a070"));c.paint();r=np.random.default_rng(21)
    glow(l,1400,560,800,"f0a060",.4);c.new_path();c.set_source_rgba(*h("f8d8a0"));c.arc(1400,540,56,0,7);c.fill()
    ridge(c,[(-100,470),(400,520),(900,560),(1400,560),(2050,480)],"6a5460");ridge(c,[(-100,640),(500,600),(1100,620),(2050,650)],"4a3c46")
    for row,(y,z,k,n) in enumerate(((640,150,"4c3e48",30),(710,215,"32282f",21))):
        for i in range(n): person(c,-90+(i+r.uniform(.2,.8))*2100/n,y+r.uniform(-14,14),z*r.uniform(.9,1.06),k,int(r.choice([0,2,2,3])))
    ridge(c,[(-100,740),(500,720),(1100,730),(2050,745)],"231a1e")
    # front row : living (warm) and drowned (blue, dripping)
    X=[(60,0),(250,1),(430,0),(1230,1),(1430,0),(1620,1),(1830,0)]
    for x,w in X:
        z=r.uniform(400,440);kd=int(r.choice([0,2]));person(c,x,850,z,"1c2c40" if w else "1a1114",kd,"7aa0c0" if w else "c88858")
        if w:
            for j in range(10): a,b=x+r.uniform(-.2,.2)*z,850-r.uniform(.05,.6)*z;rect(c,a,b,3,r.uniform(12,26),"a8d0e8",.7)
            c.save();c.translate(x,853);c.scale(1,.12);c.new_path();c.set_source_rgba(*h("7a98b0",.8));c.arc(0,0,125,0,7);c.fill();c.restore()
    # old man and narrator hand in hand
    c.save();c.translate(930,853);c.scale(1,.12);c.new_path();c.set_source_rgba(*h("7a98b0",.8));c.arc(-90,0,150,0,7);c.fill();c.restore()
    person(c,820,850,500,"16263e",1,"7aa0c0");person(c,1040,850,460,"5a2420",2,"e0a070")
    for sd,x0,k in((1,905,"16263e"),(-1,960,"5a2420")):
        c.new_path();c.set_line_width(26);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*h(k))
        if sd==1: c.move_to(895,520);c.line_to(930,630)
        else: c.move_to(972,545);c.line_to(938,630)
        c.stroke()
    c.new_path();c.set_source_rgba(*h("1a0f0a"));c.arc(934,642,16,0,7);c.fill()
    for j in range(16): a,b=820+r.uniform(-90,90),850-r.uniform(20,300);rect(c,a,b,3,r.uniform(14,30),"a8d0e8",.7)
    return s,ls
def village():
    s,c=surf();ls,l=surf();lin(c,0,0,0,560,(0,"0c1424"),(1,"3a4858"));c.paint();stars(c,120,260,30,.4);r=np.random.default_rng(31)
    ridge(c,[(-100,240),(300,200),(700,330),(1200,350),(1600,220),(2050,180)],"1c2836")
    # tide marks on valley walls
    for i in range(6): ridge(c,[(-100,320+i*16),(400,370+i*11),(960,410+i*6),(1500,370+i*11),(2050,310+i*17)],("26323c","1e2a34")[i%2])
    lin(c,0,430,0,1190,(0,"3c4444"),(.4,"242a2a"),(1,"0a0c0c"));c.rectangle(-100,440,2200,760);c.fill()
    for i in range(60): x=r.uniform(-90,2000);y=450+r.random()**1.3*520;q=(y-420)*.35;c.save();c.translate(x,y);c.scale(1,.12);c.new_path();c.set_source_rgba(*h("7a94a4",.35));c.arc(0,0,q,0,7);c.fill();c.restore()
    P=[];tree=False
    for y,z,n in((490,24,14),(545,36,12),(630,56,8),(745,86,6)):
        for i in range(n): P.append((40+(i+.5+r.uniform(-.2,.2))*1840/n,y+r.uniform(-10,10),z))
    for j,(x,y,z) in enumerate(P):
        if z<50 and abs(x-1010)<100: x+=150 if x>1010 else -150
        if z>50 and not tree: baobab(c,1010,650,1.35,"0a0e10",seed=11);tree=True
        if z>50 and abs(x-1010)<190: x=1010+(230 if x>1010 else -230)
        lin(c,x-z,0,x+z,0,(0,"5a5248"),(1,"2a2622"));poly(c,[(x-z,y),(x-z*.95,y-z),(x+z*.95,y-z),(x+z,y)]);lin(c,x-z,0,x+z,0,(0,"4a4a3a"),(1,"1e2018"));poly(c,[(x-z*1.3,y-z*.88),(x,y-z*1.95),(x+z*1.3,y-z*.88)])
        for q in range(5): rect(c,x-z*1.1+q*z*.5,y-z*.9,z*.08,z*r.uniform(.15,.5),"2e4636",.9)
        rect(c,x-z*.22,y-z*.72,z*.44,z*.72,"060606");lx,ly=x+z*.5,y-z*.12;c.new_path();c.set_source_rgba(*h("ffe0a0"));c.arc(lx,ly,z*.09,0,7);c.fill();glow(l,lx,ly,z*1.7,"f0a848",1);glow(l,lx,y+z*.06,z*1.5,"d08a3a",.4,.25)
        if z>50: person(c,x-z*.75,y+4,z*1.05,"08090a",int(r.choice([0,2])),"6a8090")
    # well
    c.save();c.translate(-240,30)
    rect(c,1190,690,120,70,"4a4640");c.save();c.translate(1250,690);c.scale(1,.25);c.new_path();c.set_source_rgba(*h("6a645a"));c.arc(0,0,62,0,7);c.fill();c.set_source_rgba(*h("040404"));c.arc(0,0,48,0,7);c.fill();c.restore();rect(c,1192,590,8,104,"1a1410");rect(c,1300,590,8,104,"1a1410");rect(c,1184,586,132,10,"1a1410")
    c.restore()
    return s,ls
FN=dict(town=town,studio=studio,visitor=visitor,archive=archive,lake=lake,notice=notice,climb=climb,dawn=dawn,village=village)
