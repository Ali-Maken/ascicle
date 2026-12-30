from ascicle import Scene, Sprite

WHEELS = (r"""
               
               
(o)o (|)=(|)(o\
""", r"""
                         
                         
                         
                         
 (o)(o) (|)=(|)=(|) (o)\\
""", r"""
                                                       
                                                       
                                                       
                                                       
                                                       
                                                       
                                                       
                                                       
 .d@b.  .d@b.   .d@@@b. .d@@@b. .d@@@b.  .d@b.   \\\\\ 
 8(O)8  8(O)8   8@|||@8=8@|||@8=8@|||@8  8(O)8    \\\\\
 'Y@P'  'Y@P'   'Y@@@P' 'Y@@@P' 'Y@@@P'  'Y@P'         
""")


def make_wheels():
    wheels = Sprite(*WHEELS, height=11.4, colour=[242, 246, 250])
    wheels.turned = 0
    wheels.every_frame(turn)
    return wheels


def turn(wheels, scene):
    wheels.turned += 6 * scene.pace * scene.seconds
    spoke = "|/-\\"[int(wheels.turned % 4)]
    wheels.versions = [drawing.replace("|", spoke) for drawing in WHEELS]


if __name__ == "__main__":
    scene = Scene()
    wheels = make_wheels()
    wheels.y = 50
    wheels.scale = 3
    scene.add(wheels)
    scene.play()
