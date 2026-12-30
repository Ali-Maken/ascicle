from ascicle import Sprite

SPOKES_UPRIGHT = r"""
                
                
                
d||b        d||b
Y||P        Y||P
""", r"""
                                     
                                     
                                     
                                     
                                     
                                     
                                     
  .d@@@b.                   .d@@@b.  
 d@  |  @b                 d@  |  @b 
 8@--O--@8                 8@--O--@8 
 'Y@@|@@P'                 'Y@@|@@P' 
"""
SPOKES_TILTED = r"""
                
                
                
d\/b        d\/b
Y/\P        Y/\P
""", r"""
                                     
                                     
                                     
                                     
                                     
                                     
                                     
  .d@@@b.                   .d@@@b.  
 d@ \ / @b                 d@ \ / @b 
 8@  O  @8                 8@  O  @8 
 'Y@/@\@P'                 'Y@/@\@P' 
"""


def make_wheels():
    wheels = Sprite(*SPOKES_UPRIGHT, height=14, colour=[240, 246, 252])
    wheels.turned = 0
    wheels.every_frame(turn)
    return wheels


def turn(wheels, scene):
    wheels.turned += 5 * scene.pace * scene.seconds
    are_spokes_upright = wheels.turned % 1 < 0.5
    wheels.versions = SPOKES_UPRIGHT if are_spokes_upright else SPOKES_TILTED
