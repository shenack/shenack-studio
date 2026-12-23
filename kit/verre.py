import bpy,math,sys
from mathutils import Vector
R=math.radians
FONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def glass(name,col,rough=.03,shadow=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;n.nodes.clear()
    o=n.nodes.new('ShaderNodeOutputMaterial');mx=n.nodes.new('ShaderNodeMixShader')
    p=n.nodes.new('ShaderNodeBsdfPrincipled');t=n.nodes.new('ShaderNodeBsdfTransparent');l=n.nodes.new('ShaderNodeLightPath')
    p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough
    p.inputs['Transmission Weight'].default_value=1;p.inputs['IOR'].default_value=1.42
    p.inputs['Coat Weight'].default_value=.6;p.inputs['Coat Roughness'].default_value=.02
    tc=n.nodes.new('ShaderNodeTexCoord');no=n.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6
    ad=n.nodes.new('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=(.7,.7,.7);vo=n.nodes.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=1.7
    ra=n.nodes.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].color=(1,1,1,1);ra.color_ramp.elements[1].color=(0,0,0,1);ra.color_ramp.elements[1].position=.085;ra.color_ramp.interpolation='EASE'
    mu=n.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.42
    n.links.new(tc.outputs['Object'],no.inputs['Vector']);n.links.new(no.outputs['Color'],ad.inputs[0]);n.links.new(tc.outputs['Object'],ad.inputs[2]);n.links.new(ad.outputs[0],vo.inputs['Vector']);n.links.new(vo.outputs['Distance'],ra.inputs[0]);n.links.new(ra.outputs[0],mu.inputs[0]);n.links.new(mu.outputs[0],p.inputs['Emission Strength'])
    p.inputs['Emission Color'].default_value=(.35,.80,1,1)
    t.inputs[0].default_value=(*(shadow or (.42,.66,1)),1)
    n.links.new(l.outputs['Is Shadow Ray'],mx.inputs[0]);n.links.new(p.outputs[0],mx.inputs[1]);n.links.new(t.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],o.inputs[0])
    return m
def fin(ob,mat,bev=.05,smooth=True):
    ob.data.materials.clear();ob.data.materials.append(mat)
    if bev:
        b=ob.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;b.limit_method='ANGLE'
    for p in ob.data.polygons:p.use_smooth=smooth
    if bev:
        w=ob.modifiers.new('w','WEIGHTED_NORMAL')
    return ob
def box(c,s,mat,rot=(0,0,0),bev=.05):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=s
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return fin(o,mat,min(bev,min(s)*.45))
def cyl(c,r,d,mat,rot=(0,0,0),bev=.03):
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=c,rotation=rot);return fin(bpy.context.object,mat,min(bev,d*.45))
def sph(c,r,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=c);return fin(bpy.context.object,mat,0)
def tor(c,R_,r,mat,rot=(R(90),0,0)):
    bpy.ops.mesh.primitive_torus_add(major_segments=120,minor_segments=32,major_radius=R_,minor_radius=r,location=c,rotation=rot);return fin(bpy.context.object,mat,0)
def poly(pts,d,mat,loc=(0,0,0),rot=(0,0,0),bev=.05):
    # outline in x,z, extruded along y
    n=len(pts);v=[(x,-d/2,z) for x,z in pts]+[(x,d/2,z) for x,z in pts]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
    return fin(o,mat,bev)
def lathe(pr,mat,loc,rot,seg=96):
    v=[];f=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in pr:v.append((r*math.cos(a),r*math.sin(a),z))
    k=len(pr)
    for i in range(seg):
        for j in range(k-1):
            a=i*k+j;b=((i+1)%seg)*k+j;f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);me.validate();o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=1e-4);bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
    return fin(o,mat,0)
def group(obs,loc=(0,0,0),rot=(0,0,0)):
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
    for o in obs:o.parent=e
    e.location=loc;e.rotation_euler=rot;return e
def check(x,y,z,s,mat):
    return poly([(-.5,0),(-.33,.17),(-.12,-.04),(.38,.46),(.55,.29),(-.12,-.38)],.09,mat,(x,y,z),bev=.02) if s==1 else poly([(a*s,b*s) for a,b in[(-.5,0),(-.33,.17),(-.12,-.04),(.38,.46),(.55,.29),(-.12,-.38)]],.09,mat,(x,y,z),bev=.02)
def build(k):
    B=glass('B',(.05,.33,1),shadow=(.35,.62,1));L=glass('L',(.34,.68,1),shadow=(.75,.88,1));D=glass('D',(.005,.10,.92),shadow=(.2,.42,1))
    if k==1:
        g=[box((0,0,.08),(2.9,1.2,.16),D),box((0,.2,1.05),(2.6,.8,1.8),L,bev=.07),box((.62,-.24,.72),(.72,.12,1.1),B),box((-.5,-.24,.85),(1.15,.12,.85),B),sph((.36,-.36,.7),.05,D)]
        for i in range(7):
            x=-1.26+i*.42;m=B if i%2==0 else L
            g.append(box((x,-.36,1.92),(.41,.95,.11),m,(R(24),0,0),.05));g.append(cyl((x,-.79,1.66),.2,.1,m,(R(90),0,0)))
        g.append(box((0,.2,2.2),(1.7,.22,.36),D,bev=.06));group(g,rot=(0,0,R(-20)))
    if k==2:
        pr=[(0,1.25)]+[(math.sin(R(a)),.25+math.cos(R(a))) for a in range(6,126,5)]+[(.66,-.55),(.52,-.8),(.44,-.98),(0,-.98)]
        pr=[(r*.95,z) for r,z in pr]
        g=[lathe(pr,B,(0,0,0),(0,0,0))]
        for i in range(4):g.append(tor((0,0,-1.05-.13*i),.36,.085,D if i%2==0 else L,(0,0,0)))
        g+= [cyl((0,0,-1.25),.35,.5,L),cyl((0,0,-1.55),.2,.16,D),tor((0,0,.2),.2,.035,D,(R(90),0,0)),cyl((-.17,0,-.35),.03,1.05,D),cyl((.17,0,-.35),.03,1.05,D)]
        group(g,(.15,0,.93),(R(90),R(0),R(0))).rotation_euler=(R(0),R(-101),R(-22))
    if k==3:
        sph((0,0,.42),.42,B);box((.04,0,.93),(2.5,.7,.16),D)
        box((-.62,0,1.36),(.7,.6,.7),L,(0,0,R(8)),.08);box((.18,0,1.36),(.7,.6,.7),B,(0,0,R(-6)),.08);box((.92,0,1.31),(.6,.55,.6),L,(0,0,R(12)),.08)
        box((-.2,0,2.02),(.62,.55,.62),B,(0,R(-7),R(10)),.08);box((.52,0,1.98),(.5,.5,.5),D,(0,R(9),R(-8)),.07)
    if k==4:
        t=[poly([(-.95,0),(-.55,.5),(1.1,.5),(1.1,-.5),(-.55,-.5)],.18,B,bev=.06),tor((-.55,-.02,0),.13,.05,D),tor((-.95,-.02,.18),.36,.03,D)]
        group(t,(-.35,.35,.95),(R(-8),R(24),R(10)))
        g=[tor((0,0,0),.72,.1,D),cyl((0,0,0),.68,.07,L,(R(90),0,0)),cyl((0,0,-1.03),.1,.62,B),cyl((0,0,-1.5),.15,.55,D,bev=.07)]
        group(g,(.62,-.5,1.62),(R(-6),R(-32),0))
    if k==5:
        g=[box((0,0,.7),(1.6,.62,1.3),B,bev=.16),cyl((0,-.32,.8),.17,.08,D,(R(90),0,0)),box((0,-.33,.55),(.12,.08,.36),D)]
        bpy.ops.curve.primitive_bezier_curve_add();c=bpy.context.object;s=c.data;s.splines.clear();sp=s.splines.new('POLY')
        pts=[(-.5,1.2),(-.5,2.0)]+[(-.5*math.cos(R(a)),2.0+.5*math.sin(R(a))) for a in range(5,181,5)]+[(.5,1.72)]
        sp.points.add(len(pts)-1)
        for p,(x,z) in zip(sp.points,pts):p.co=(x,0,z,1)
        s.dimensions='3D';s.bevel_depth=.12;s.bevel_resolution=10;s.use_fill_caps=True;s.materials.append(L);g.append(c)
        group(g,(-.65,0,0),(0,0,R(-14)))
        g=[tor((0,0,0),.33,.11,D),cyl((0,0,-.95),.1,1.3,B),box((.2,0,-1.42),(.32,.13,.14),B),box((.17,0,-1.15),(.26,.13,.14),B)]
        group(g,(1.15,-.35,1.72),(R(-8),R(-12),0))
    if k==6:
        g=[box((0,0,1.25),(1.9,.16,2.4),B,bev=.08),box((0,-.1,1.17),(1.62,.08,2.0),L,bev=.04),box((0,-.12,2.42),(.8,.2,.26),D,bev=.08),tor((0,-.12,2.6),.14,.045,D)]
        for i in range(4):
            z=1.9-i*.47;g+=[check(-.5,-.2,z-.03,.42,D),box((.22,-.17,z),(.8,.07,.11),B,bev=.04)]
        group(g,(0,.2,.02),(R(-10),0,R(-16)))
    if k==7:
        g=[tor((0,0,0),1.02,.14,D),cyl((0,.03,0),.98,.12,L,(R(90),0,0)),tor((0,0,1.32),.17,.05,B),cyl((0,0,1.13),.1,.12,D)]
        n=[poly([(-.17,0),(0,.78),(.17,0)],.1,D,(0,-.13,0),bev=.03),poly([(-.17,0),(0,-.78),(.17,0)],.1,B,(0,-.13,0),bev=.03),sph((0,-.2,0),.09,L)]
        q=group(n,rot=(0,R(38),0));q2=group(g+[q])
        for a in range(0,360,30):
            o=box((.8*math.sin(R(a)),-.06,.8*math.cos(R(a))),(.045,.05,.16 if a%90==0 else .09),D,(0,R(a),0),.015);o.parent=q2
        q2.location=(0,0,1.16);q2.rotation_euler=(R(-9),0,R(-17))
    if k==8:
        g=[box((-1.05,0,.3),(.92,.9,.6),L,bev=.07),box((0,0,.55),(.92,.9,1.1),B,bev=.07),box((1.05,0,.82),(.92,.9,1.64),D,bev=.07)]
        a=math.atan2(.55,1.05)
        g.append(poly([(-1.5,-.09),(-1.5,.09),(.7,.09),(.7,.32),(1.25,0),(.7,-.32),(.7,-.09)],.18,B,(-.1,-.1,1.72),(0,-a,0),.05));group(g,rot=(0,0,R(-14)))
    if k==9:
        W=glass('W',(1.0,.72,.28),shadow=(1,.9,.7))
        g=[cyl((0,0,.09),.62,.18,D,bev=.07),cyl((0,0,.24),.13,.16,B)]
        def arm(a,b,r,m):
            v=Vector(b)-Vector(a);o=cyl((Vector(a)+Vector(b))/2,r,v.length,m);o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return o
        g+=[arm((0,0,.3),(-.42,0,1.35),.06,B),sph((-.42,0,1.35),.12,D),arm((-.42,0,1.35),(.42,0,2.2),.06,B),sph((.42,0,2.2),.12,D)]
        pr=[(.0,.38),(.2,.36),(.24,.2),(.58,-.32),(.62,-.34),(.58,-.37),(.2,.12),(0,.14)]
        g+=[lathe(pr,B,(.62,0,2.0),(0,R(-24),0)),sph((.72,0,1.8),.2,W)]
        group(g,(-.95,.1,0))
        l=bpy.data.lights.new('lamp','SPOT');l.energy=260;l.color=(1,.80,.5);l.spot_size=R(95);l.spot_blend=.9;l.shadow_soft_size=.2
        o=bpy.data.objects.new('lamp',l);bpy.context.collection.objects.link(o);o.location=(-.12,-.05,1.55);o.rotation_euler=(Vector((.55,-.3,0))-o.location).to_track_quat('-Z','Y').to_euler()
        c=[box((0,0,.1),(1.05,1.35,.16),B,bev=.06),box((0,.44,.2),(.82,.26,.08),L,bev=.03)]
        for i in range(3):
            for j in range(4):c.append(box((-.29+i*.29,.12-j*.2,.21),(.2,.14,.1),D if i==2 else L,bev=.03))
        group(c,(.95,-.35,.28),(R(24),0,R(-16)))
    if k==10:
        # appareil photo
        g=[box((0,0,.62),(1.75,.6,1.1),B,bev=.12),box((-.1,0,1.24),(.62,.46,.24),D,bev=.07),cyl((.58,0,1.24),.11,.14,D),tor((0,-.36,.6),.4,.09,D),cyl((0,-.36,.6),.38,.2,L,(R(90),0,0)),tor((0,-.47,.6),.22,.04,B),box((-.66,-.31,.98),(.26,.05,.14),L,bev=.02)]
        group(g,(0,.1,.02),(0,0,R(-12)))
        # micro
        pr=[(0,-1.5),(.13,-1.5),(.16,-1.45),(.22,-.05),(.2,0),(0,0)]
        m=[lathe(pr,B,(0,0,0),(0,0,0)),tor((0,0,.02),.24,.06,D,(0,0,0)),sph((0,0,.3),.36,L),tor((0,0,.3),.36,.03,D,(0,0,0)),tor((0,0,.3),.36,.018,D,(R(90),0,0))]
        group(m,(-1.62,-.1,1.62),(R(-6),R(-16),0))
        # pinceau
        p=[lathe([(0,-1.35),(.05,-1.33),(.1,-.4),(.075,.35),(0,.35)],B,(0,0,0),(0,0,0)),cyl((0,0,.5),.12,.36,L),lathe([(0,.66),(.12,.66),(.2,.88),(.15,1.12),(0,1.42)],D,(0,0,0),(0,0,0))]
        group(p,(1.55,-.1,1.42),(R(-6),R(15),0))
    if k==11:
        def solid(n,c,met,ro):
            m=bpy.data.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=ro;p.inputs['Coat Weight'].default_value=.7;return m
        G=solid('G',(.93,.97,1),0,.25);N=solid('N',(.006,.045,.62),0,.3)
        fnt=bpy.data.fonts.load(FONT)
        def tag(loc,rot,sc):
            a=[(-.30,.42),(-.17,.62),(.17,.62),(.30,.42),(.30,-.5),(-.30,-.5)]
            t=[poly(a,.09,G,bev=.035),tor((0,-.05,.47),.05,.024,N)]
            bpy.ops.object.text_add();x=bpy.context.object;d=x.data;d.body='\u20ac';d.font=fnt;d.size=.74;d.extrude=.012;d.offset=.022;d.align_x='CENTER';d.align_y='CENTER';d.materials.append(N);x.rotation_euler=(R(90),0,0);x.location=(-.01,-.06,-.03);t.append(x)
            c=cyl((0,.0,.62),.014,.4,N,bev=.002);c.location=(0,0,.63);t.append(c)
            e=group(t,loc,rot);e.scale=(sc,)*3;return e
        g=[box((0,0,.62),(1.75,.6,1.1),B,bev=.12),box((-.1,0,1.24),(.62,.46,.24),D,bev=.07),cyl((.58,0,1.24),.11,.14,D),tor((0,-.36,.6),.4,.09,D),cyl((0,-.36,.6),.38,.2,L,(R(90),0,0)),tor((0,-.47,.6),.22,.04,B),box((-.66,-.31,.98),(.26,.05,.14),L,bev=.02)]
        group(g,(-.05,.2,.02),(0,0,R(-12)))
        pr=[(0,-1.5),(.13,-1.5),(.16,-1.45),(.22,-.05),(.2,0),(0,0)]
        m=[lathe(pr,B,(0,0,0),(0,0,0)),tor((0,0,.02),.24,.06,D,(0,0,0)),sph((0,0,.3),.36,L),tor((0,0,.3),.36,.03,D,(0,0,0)),tor((0,0,.3),.36,.018,D,(R(90),0,0))]
        group(m,(-1.62,.1,1.62),(R(-6),R(-16),0))
        p=[lathe([(0,-1.35),(.05,-1.33),(.1,-.4),(.09,.35),(0,.35)],B,(0,0,0),(0,0,0)),cyl((0,0,.5),.12,.36,L),lathe([(0,.66),(.12,.66),(.17,.76),(.2,.88),(.19,1.0),(.14,1.14),(.07,1.3),(0,1.42)],D,(0,0,0),(0,0,0))]
        group(p,(1.5,.1,1.42),(R(-6),R(15),0))
        tag((-1.22,-.62,.78),(R(-6),R(9),R(-8)),.98)
        tag((.62,-.72,.55),(R(-6),R(-9),R(8)),.98)
        tag((1.72,-.55,1.02),(R(-6),R(-7),R(10)),.92)
    if k==12:
        pr=[(0,-1.5),(.13,-1.5),(.16,-1.45),(.22,-.05),(.2,0),(0,0)]
        m=[lathe(pr,B,(0,0,0),(0,0,0)),tor((0,0,.02),.24,.06,D,(0,0,0)),sph((0,0,.3),.36,L),tor((0,0,.3),.36,.03,D,(0,0,0)),tor((0,0,.3),.36,.018,D,(R(90),0,0))]
        group(m,(-.12,0,1.62),(R(-6),R(-16),0))
    if k==13:
        g=[box((0,0,.62),(1.75,.6,1.1),B,bev=.12),box((-.1,0,1.24),(.62,.46,.24),D,bev=.07),cyl((.58,0,1.24),.11,.14,D),tor((0,-.36,.6),.4,.09,D),cyl((0,-.36,.6),.38,.2,L,(R(90),0,0)),tor((0,-.47,.6),.22,.04,B),box((-.66,-.31,.98),(.26,.05,.14),L,bev=.02)]
        group(g,(0,0,.45),(0,0,R(-12)))
    if k==14:
        p=[lathe([(0,-1.35),(.05,-1.33),(.1,-.4),(.09,.35),(0,.35)],B,(0,0,0),(0,0,0)),cyl((0,0,.5),.12,.36,L),lathe([(0,.66),(.12,.66),(.17,.76),(.2,.88),(.19,1.0),(.14,1.14),(.07,1.3),(0,1.42)],D,(0,0,0),(0,0,0))]
        group(p,(0,0,1.15),(R(-6),R(15),0))
    if k in(31,32,33):
        u=.0262;z0,hh,m={31:(0,70,L),32:(70,10,D),33:(80,20,D)}[k]
        o=box((0,0,-.28+(z0+hh/2)*u),(1.35,.85,hh*u-.018),m,bev=.06);o.rotation_euler=(0,0,R(-18))
def render(k,w,h,out,smp,pct=100,mask=False):
    reset();sc=bpy.context.scene
    if k:build(k)
    bpy.ops.mesh.primitive_plane_add(size=200);f=bpy.context.object;m=bpy.data.materials.new('f');m.use_nodes=True
    p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.40,.50,.62,1);p.inputs['Roughness'].default_value=.9;f.data.materials.append(m)
    wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;n=wd.node_tree
    bg=n.nodes['Background'];tc=n.nodes.new('ShaderNodeTexCoord');sx=n.nodes.new('ShaderNodeSeparateXYZ');cr=n.nodes.new('ShaderNodeValToRGB')
    n.links.new(tc.outputs['Generated'],sx.inputs[0]);n.links.new(sx.outputs['Z'],cr.inputs[0]);n.links.new(cr.outputs[0],bg.inputs[0])
    e=cr.color_ramp.elements;e[0].color=(.62,.80,1,1);e[1].color=(1,1,1,1);x=e.new(.35);x.color=(.62,.82,1,1);bg.inputs[1].default_value=.75
    def area(loc,s,en,col=(1,1,1),sy=None):
        l=bpy.data.lights.new('a','AREA');l.energy=en;l.size=s;l.color=col
        if sy:l.shape='RECTANGLE';l.size_y=sy
        o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.5,-3,5),1.8,420,sy=3);area((4,-1.5,4),1.3,260,sy=3);area((.5,4,3.5),3,160)
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co
    c.lens=70;c.sensor_fit='VERTICAL';c.sensor_height=24;co.location=(0,-10.6,3.3)
    co.rotation_euler=(Vector((0,0,1.13))-co.location).to_track_quat('-Z','Y').to_euler()
    r=sc.render;r.engine='CYCLES';r.resolution_x=w;r.resolution_y=h;r.resolution_percentage=pct;r.image_settings.file_format='PNG';r.filepath=out
    cy=sc.cycles;cy.samples=smp;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=16;cy.transmission_bounces=14;cy.transparent_max_bounces=16;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=6
    sc.view_settings.view_transform='Standard'
    if mask:
        r.film_transparent=True;f.visible_camera=False;r.image_settings.color_mode='RGBA'
    bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    ks,w,h,smp,pct,pre=[int(x) for x in sys.argv[1].split(',')],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
    for k in ks:render(k,w,h,f'/home/claude/carrousel/r/{pre}{k}.png',smp,pct,True)
