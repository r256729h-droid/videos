from lib import *
def hotel(dawn=False):
    s,c=surf();r=np.random.default_rng(3)
    if dawn: lin(c,0,0,0,900,(0,"1a2436"),(.6,"4d5564"),(1,"a07f74"))
    else: lin(c,0,0,0,900,(0,"060a12"),(.6,"15212e"),(1,"2b3b46"))
    c.paint()
    lay=("39465a","26323f","161e28") if dawn else ("152029","0e161e","080d13")
    for k,(y,hh) in zip(lay,((760,260),(850,340),(930,420))):
        c.set_source_rgba(*h(k));c.move_to(-100,1200)
        for x in range(-100,2050,60): c.line_to(x,y-40+30*math.sin(x/230+hh))
        c.line_to(2050,1200);c.fill()
        for x in range(-100,2050,int(hh*.23)):
            if hh>400 and 480<x<1440: continue
            pine(c,x+r.uniform(-20,20),y+20,hh*r.uniform(.6,1.1),k,r)
    b="1d2229" if dawn else "0d1117"
    rect(c,600,420,720,480,b);poly(c,[(560,424),(680,250),(1240,250),(1360,424)],"14181e" if dawn else "080b10")
    rect(c,760,190,50,90,b);rect(c,1130,200,46,80,b)
    for x in(730,960,1190): poly(c,[(x-46,370),(x,296),(x+46,370)],b);rect(c,x-36,350,72,60,b)
    ls,l=surf();win=[]
    for f in range(3):
        for i in range(7): win.append((640+i*96,456+f*118))
    on={2,5,9,11,15} if not dawn else {10}
    for i,(x,y) in enumerate(win):
        if 14<=i and i==17: continue
        lit=i in on;rect(c,x-5,y-5,64,86,"05070a");rect(c,x,y,54,76,"c98f3e" if lit else ("3b4350" if dawn else "18202a"))
        if lit: glow(l,x+27,y+38,150,"e09a3c",.55)
        rect(c,x+25,y,4,76,"05070a");rect(c,x,y+34,54,4,"05070a")
    # porch
    rect(c,896,760,128,140,"05070a");rect(c,912,776,96,124,"8a5a26");rect(c,958,776,4,124,"05070a")
    poly(c,[(860,764),(960,716),(1060,764)],"06080b");rect(c,870,760,10,140,"06080b");rect(c,1040,760,10,140,"06080b")
    glow(l,960,810,330,"e8a04a",.6)
    text(c,"HÔTEL",960,704,34,"c9a56a",.85)
    rect(c,-100,896,2200,300,"10161a" if dawn else "080c10")
    poly(c,[(900,898),(1020,898),(1500,1190),(420,1190)],"2a2f35" if dawn else "151b20")
    glow(l,960,960,420,"c98a3c",.3,.3)
    for x,sz in((-20,900),(150,620),(1790,680),(1960,940)): pine(c,x,1190,sz,"04070a" if not dawn else "0c1218",r)
    if dawn: glow(l,1500,700,700,"d08a6a",.25,.5)
    return s,ls
def desk():
    s,c=surf();lin(c,0,0,0,800,(0,"0d0b0c"),(1,"2a1d18"));c.paint()
    for x in range(-100,2050,64): rect(c,x,-60,30,860,"3a2620",.35)
    rect(c,-100,520,2200,16,"140c09")
    # key rack
    rect(c,250,110,560,370,"1a100b");rect(c,266,126,528,338,"3a2417")
    for i in range(20):
        x=296+(i%5)*108;y=150+(i//5)*82
        n=i+1;rect(c,x-6,y-4,84,70,"24150d");text(c,str(n),x+36,y+16,17,"c7a56d",.9)
        if n!=9:
            c.set_source_rgba(*h("a88446"));c.set_line_width(4);c.arc(x+36,y+30,7,0,7);c.stroke();rect(c,x+34,y+37,4,22,"a88446");rect(c,x+38,y+50,7,4,"a88446")
    # clock, 3h
    c.set_source_rgba(*h("120b08"));c.arc(960,230,92,0,7);c.fill();c.set_source_rgba(*h("cdbb94"));c.arc(960,230,80,0,7);c.fill()
    for i in range(12):
        c.save();c.translate(960,230);c.rotate(i*math.pi/6);rect(c,-2,-74,4,12,"20140e");c.restore()
    rect(c,957,168,6,64,"20140e");rect(c,960,226,46,8,"20140e")
    # switchboard
    rect(c,1130,250,560,400,"150d09");rect(c,1146,266,528,368,"2f1d13");ls,l=surf()
    for i in range(20):
        x=1196+(i%5)*107;y=306+(i//5)*88;k="4a3a28"
        if i==8:k="ff6a3a";glow(l,x,y,170,"ff4a20",.9)
        c.set_source_rgba(*h("0c0705"));c.arc(x,y,19,0,7);c.fill();c.set_source_rgba(*h(k));c.arc(x,y,13,0,7);c.fill();text(c,str(i+1),x,y+40,17,"c7a56d",.9)
    # counter
    lin(c,0,760,0,1140,(0,"4a2c1b"),(.08,"2b180f"),(1,"0d0705"));c.rectangle(-100,760,2200,440);c.fill();rect(c,-100,752,2200,14,"7a4a2b")
    for x in range(-60,2050,300): rect(c,x,830,250,300,"1a0e08",.7)
    phone(c,1290,762,1.25)
    # lamp
    rect(c,466,560,12,196,"8a6a34");c.save();c.translate(472,752);c.scale(1,.22);c.set_source_rgba(*h("6d5228"));c.arc(0,0,78,0,7);c.fill();c.restore()
    c.set_source_rgba(*h("2f6a4c"));c.move_to(340,570);c.curve_to(360,480,584,480,604,570);c.close_path();c.fill();rect(c,340,568,264,8,"e8d7a0")
    glow(l,472,600,620,"e0a04c",.75);glow(l,472,760,560,"d08a3a",.45,.3)
    return s,ls
def corridor():
    s,c=surf();ls,l=surf();vx,vy=960,430
    A,B=(-140,-60,2060,1250),(770,290,1150,640)
    def P(sd,d,v): # sd 0 left 1 right; d 0..1 perspective; v 0 top..1 bottom
        t=1-1/(1+3.4*d); t/=1-1/4.4
        x=(A[0]+(B[0]-A[0])*t) if sd==0 else (A[2]+(B[2]-A[2])*t)
        a=A[1]+(B[1]-A[1])*t;b=A[3]+(B[3]-A[3])*t;return x,a+(b-a)*v
    lin(c,0,0,0,300,(0,"0a0808"),(1,"231916"));poly(c,[P(0,0,0),P(1,0,0),P(1,1,0),P(0,1,0)])
    lin(c,0,640,0,1150,(0,"33150f"),(1,"100605"));poly(c,[P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1)])
    poly(c,[(400,1190),(1520,1190),(1050,640),(870,640)],"57201a");
    for sd in(0,1):
        lin(c,*((-140,0,770,0) if sd==0 else (2060,0,1150,0)),(0,"120c0c"),(1,"4a3228"));poly(c,[P(sd,0,0),P(sd,1,0),P(sd,1,1),P(sd,0,1)])
        for i in range(60):
            d=i/60;poly(c,[P(sd,d,.0),P(sd,d+.007,.0),P(sd,d+.007,.66),P(sd,d,.66)],"6a4536",.4)
        poly(c,[P(sd,0,.66),P(sd,1,.66),P(sd,1,.69),P(sd,0,.69)],"1c0f0a");poly(c,[P(sd,0,.69),P(sd,1,.69),P(sd,1,1),P(sd,0,1)],"1d110c",.8)
        ds=[(.1,.23,"6"),(.36,.48,"7"),(.62,.73,"8")] if sd==0 else [(.1,.23,"12"),(.36,.48,"11"),(.62,.73,"10")]
        for a,b,n in ds:
            poly(c,[P(sd,a-.015,.17),P(sd,b+.015,.17),P(sd,b+.015,1),P(sd,a-.015,1)],"0e0705");poly(c,[P(sd,a,.2),P(sd,b,.2),P(sd,b,1),P(sd,a,1)],"3b2015")
            for u,v in((.26,.52),(.6,.93)): poly(c,[P(sd,a+(b-a)*.2,u),P(sd,b-(b-a)*.2,u),P(sd,b-(b-a)*.2,v),P(sd,a+(b-a)*.2,v)],"27140c")
            x,y=P(sd,(a+b)/2,.235);z=abs(P(sd,a,0)[0]-P(sd,b,0)[0])*.17;text(c,n,x,y+z*.35,z,"d1ab62")
        for d in(.29,.55,.84):
            x,y=P(sd,d,.3);x+=(8 if sd==0 else -8);q=80*(1-d)+22;rect(c,x-q*.1,y-q*.25,q*.2,q*.5,"f0c06a");glow(l,x,y,q*4.6,"d98a3a",.55)
    # end wall : paler paper
    rect(c,B[0],B[1],B[2]-B[0],B[3]-B[1],"4d372b");rect(c,860,335,200,305,"8a7257")
    for x in range(774,1150,14): rect(c,x,B[1],5,350,"6a4536",.4)
    rect(c,B[0],624,380,16,"1c0f0a");glow(l,960,470,330,"c98f50",.28)
    return s,ls
def book():
    s,c=surf();lin(c,0,0,0,1100,(0,"0b0706"),(1,"2c190f"));c.paint()
    for y in range(-50,1150,120): rect(c,-100,y,2200,4,"000000",.4)
    c.save();c.translate(960,540);c.rotate(-.03)
    rect(c,-790,-400,1580,830,"2b0f0b");rect(c,-764,-388,1528,790,"8d7a58")
    for sd in(-1,1):
        lin(c,0,0,sd*750,0,(0,"8a7550"),(.12,"cbb88c"),(1,"d8c79c"));c.rectangle(min(0,sd*750),-380,750,770);c.fill()
        for i in range(12): rect(c,min(sd*50,sd*700),-250+i*52,650,2,"7d6b4c",.55)
    k="2a1c18"
    text(c,"Arrivées",-375,-300,44,k,.9,it=True);text(c,"Départs",375,-300,44,k,.9,it=True)
    R=[("nov. 1996","Hélène Morvan","ch. 9"),("nov. 2006","Claire Aubert","ch. 9"),("nov. 2016","Inès Caradec","ch. 9")]
    for i,(a,b,d) in enumerate(R):
        y=-160+i*104;text(c,a,-690,y,30,k,.75,it=True,center=False);text(c,b,-510,y,40,k,.85,it=True,center=False);text(c,d,-130,y,30,k,.75,it=True,center=False)
        text(c,"—",375,y,36,k,.45)
    y=152;text(c,"nov. 2026",-690,y,30,"120606",1,it=True,center=False);text(c,"ch. 9",-130,y,30,"120606",1,it=True,center=False)
    c.set_source_rgba(*h("120606"));c.set_line_width(5);c.move_to(-505,y);r=np.random.default_rng(5);x=-505
    for i in range(13): c.curve_to(x+6,y-44*r.uniform(.4,1),x+18,y-40*r.uniform(.3,1),x+24,y+r.uniform(-3,8));x+=24
    c.stroke();c.arc(-176,y+14,9,0,7);c.fill();rect(c,-179,y+14,5,46,"120606");
    lin(c,-90,0,90,0,(0,"8a7550"),(.5,"3a2a1a"),(1,"8a7550"));c.rectangle(-9,-380,18,770);c.fill();c.restore()
    ls,l=surf();glow(l,520,380,900,"d99a48",.42)
    # shadow
    g=C.RadialGradient(760,520,380,860,540,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.93);c.set_source(g);c.paint();return s,ls
def wall():
    s,c=surf();ls,l=surf();lin(c,0,0,0,1100,(0,"1d1413"),(1,"3a261d"));c.paint()
    for x in range(-100,2050,46):
        rect(c,x,-60,18,860,"5a3a2d",.35)
    for x in range(-90,2050,92):
        for y in range(-20,790,92): c.set_source_rgba(*h("7a5440",.28));c.save();c.translate(x+32,y);c.rotate(.785);c.rectangle(-9,-9,18,18);c.fill();c.restore()
    rect(c,-100,790,2200,18,"150b07");rect(c,-100,808,2200,200,"1f120c");rect(c,-100,1000,2200,200,"1d0a08")
    def door(x,w,n):
        rect(c,x-20,190,w+40,812,"0d0604");rect(c,x,212,w,790,"3b2015")
        for y,q in((330,280),(660,290)): rect(c,x+w*.16,y,w*.68,q,"26130b")
        text(c,n,x+w/2,300,62,"d1ab62");c.set_source_rgba(*h("b08a45"));c.arc(x+w-36,630,15,0,7);c.fill()
    door(60,330,"8");door(1530,330,"10")
    # torn hole
    r=np.random.default_rng(8);pt=[]
    for y in range(120,1001,40): pt.append((700+r.uniform(-60,30),y))
    pr=[(1220+r.uniform(-30,60),y) for y in range(1000,119,-40)]
    poly(c,pt+pr,"0a0504");rect(c,760,190,400,812,"120805");rect(c,784,214,352,788,"482617")
    for y,q in((340,270),(660,280)): rect(c,840,y,240,q,"2c160c")
    text(c,"9",960,305,74,"e8c070");c.set_source_rgba(*h("d0a552"));c.arc(1096,630,17,0,7);c.fill()
    for i in range(16):
        sd=i%2;x=(700 if sd==0 else 1220)+r.uniform(-30,30);y=r.uniform(130,800);q=r.uniform(90,230);d=(-1 if sd==0 else 1)
        poly(c,[(x,y),(x+d*30,y-20),(x+d*r.uniform(20,60),y+q),(x+d*8,y+q*.8)],"8a7257" if i%3 else "6b5542")
    rect(c,784,990,352,14,"7a3c14");glow(l,960,1000,560,"f0a840",1,.32);glow(l,960,1000,260,"ffcf70",.8,.3)
    for x0 in(790,1128): rect(l,x0,214,3,780,"e09a3c",.8)
    glow(l,960,620,560,"c07a30",.22);return s,ls
def room():
    s,c=surf();ls,l=surf();lin(c,0,0,0,900,(0,"15100f"),(1,"3a2a20"));c.paint()
    for x in range(-100,2050,54): rect(c,x,-60,20,860,"5a4030",.35)
    rect(c,-100,800,2200,16,"120906");lin(c,0,816,0,1140,(0,"3a2215"),(1,"0e0705"));c.rectangle(-100,816,2200,400);c.fill()
    # bricked window
    rect(c,770,130,400,470,"1a0f0a");rect(c,794,154,352,422,"2a1713")
    for j in range(14):
        for i in range(-1,6):
            x=794+i*66+(33 if j%2 else 0);y=156+j*30;a=max(796,x);b=min(1144,x+61)
            if b>a: rect(c,a,y,b-a,26,("6a3426","5b2c20","733c2b","522820")[(i*3+j*5)%4])
    rect(c,965,154,10,422,"1a0f0a");rect(c,794,350,352,10,"1a0f0a")
    for sd in(-1,1):
        for i in range(6): 
            x=970+sd*(200+i*24);poly(c,[(x-14,110),(x+14,110),(x+20,690),(x-20,690)],("4a1f1c","381614")[i%2])
    rect(c,690,100,560,12,"8a6a34")
    # bed
    rect(c,60,430,30,470,"1a0d07");rect(c,60,430,90,240,"2c170d");poly(c,[(90,700),(610,700),(690,880),(90,880)],"b5a88e");poly(c,[(250,696),(612,696),(692,884),(270,884)],"6b2a26")
    c.set_source_rgba(*h("d6cab0"));c.move_to(104,700);c.curve_to(110,640,240,640,246,700);c.close_path();c.fill();rect(c,90,880,600,60,"1a0d07");rect(c,660,880,28,110,"1a0d07");rect(c,70,900,28,100,"1a0d07")
    # table
    rect(c,1340,730,380,22,"5a3520");rect(c,1360,752,340,130,"2f1a10");rect(c,1370,880,22,150,"1f1009");rect(c,1668,880,22,150,"1f1009");c.set_source_rgba(*h("b08a45"));c.arc(1530,815,9,0,7);c.fill()
    phone(c,1480,731,1.05);rect(c,1640,600,10,132,"8a6a34");poly(c,[(1596,520),(1694,520),(1730,612),(1560,612)],"e0b878")
    glow(l,1645,580,640,"e0a04c",.75);glow(l,1500,740,330,"d08a3a",.35,.3)
    return s,ls
FN=dict(hotel=hotel,desk=desk,corridor=corridor,book=book,wall=wall,room=room,dawn=lambda:hotel(True))
