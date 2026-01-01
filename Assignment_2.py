from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

import time
import random


#ALL Variables
Win_width, Win_height = 500,700 #window size
Score = 0 
dia_x = random.random() 
dia_down = 50 #diamond y vals for animate (initaial value-it will decrese)
ball_catcher_x = 0 #only x vales will change #basket is centered
Speed_1 = 1 #diamond speed
Speed_2 = 20
r_d,g_d,b_d = random.random(),random.random(),random.random()  
Cheat_flag=False
Last_time = time.time()


Pause = True
End = False #cross button unconditional exit
New_Game = False #arrow button new start
Collision_Check = False  
game  = True #is the game running or not


#Mid point algo
def Converting_Zone(Point,Zone_1,Zone_2): 
    x,y = Point
    if Zone_1 !=0:
        Current_Zone = Zone_1
        if Current_Zone==0:
            return (x,y)
        elif Current_Zone==1:
            return (y,x)
        elif Current_Zone==2:
            return (y,-x)
        elif Current_Zone==3:
            return (-x,y)
        elif Current_Zone==4:
            return (-x,-y)
        elif Current_Zone==5:
            return (-y,-x)
        elif Current_Zone==6:
            return (-y,x)
        elif Current_Zone==7:
            return (x,-y)
    
    elif Zone_1==0:
        Current_Zone = Zone_2
        if Current_Zone==0:
            return (x,y)
        elif Current_Zone==1:
            return (y,x)
        elif Current_Zone==2:
            return (-y,x)
        elif Current_Zone==3:
            return (-x,y)
        elif Current_Zone==4:
            return (-x,-y)
        elif Current_Zone==5:
            return (-y,-x)
        elif Current_Zone==6:
            return (y,-x)
        elif Current_Zone==7:
            return (x,-y)
        


def Find_Zone(x0,y0,x1,y1): 
    dx = x1-x0
    dy = y1-y0
    if abs(dx) > abs(dy):
        if (dx> 0):
            if (dy> 0):
                return 0
            else:
                return 7
               
        else:
            if (dy> 0):
                return 3
            else:
                return 4 
    else:
        if (dx<= 0):
            if (dy<= 0):
                return 5
            else:
                return 2
            
        else:
            if (dy<= 0):
                return 6
            else:
                return 1
            
    


def Mid_Button(x0, y0, x1, y1,r,g,b,p=3): 
    glColor3f(r,g,b)
    glPointSize(p)
    zone = Find_Zone(x0, y0, x1, y1)
    x0,y0=Converting_Zone((x0,y0),zone,0)
    x1,y1=Converting_Zone((x1,y1),zone,0)
    dx = x1-x0
    dy = y1-y0
    x,y = x0,y0
    del_E = 2*dy
    del_NE = 2*(dy-dx)
    D_init = 2*dy-dx

    while x<=x1:
        p,q = Converting_Zone((x,y),0,zone)
        glBegin(GL_POINTS)
        glVertex2f(p,q)
        glEnd()
        x= x+ 1
        if D_init< 0:
            D_init = D_init + del_E
        else:
            D_init=D_init + del_NE
            y = y+1
            

def Converting_Coordinate(x,y): 
    global Win_width, Win_height
    a_c = x - (Win_width/2)
    b_c = (Win_height/2) - y 
    return a_c,b_c

#collision detect  
def Collided(D1_x,D1_y,D1_w,D1_h,B1_x,B1_y,B1_w,B1_h):
    if (D1_x < (B1_x + B1_w)) and ((D1_x + D1_w) > B1_x) and (D1_y < (B1_y + B1_h)) and ((D1_y + D1_h) > B1_y):
        return True
    else:
        return False
    

#TOP 3 Buttons
def Shape_drawing(): 
    global Pause
   
    if Pause==True:

        Mid_Button(-15,290,15,312,.9,.7,.08) #right-down
        Mid_Button(-15,290,-15,350,.9,.7,.08) #left
        Mid_Button(15,312,-15,350,.9,.7,.08)  #right-up
        
    elif Pause== False:
        Mid_Button(12,312,12,350,.9,.7,.08)
        Mid_Button(-12,312,-12,350,.9,.7,.08)


    #Cross in RIGHT
    Mid_Button(242,298,211,344,.9,.2,.03)
    Mid_Button(242,344,211,298,.9,.2,.03)
        
  
    #Restart (arrow)
    Mid_Button(-242,323,-208,323,.03,.7,.9)
    Mid_Button(-242,323,-224,301,.03,.7,.9)
    Mid_Button(-242,323,-224,346,.03,.7,.9)

    


def Diamond():
    global dia_x, dia_down,ball_catcher_x,Pause,r_d,g_d,b_d,fall_x,Cheat_flag
    #Diamond Shape
    if game==True:
        Mid_Button(-12+dia_x,332-dia_down,0+dia_x,348-dia_down,r_d,g_d,b_d) #left-up
        Mid_Button(0+dia_x,316-dia_down,-12+dia_x,332-dia_down,r_d,g_d,b_d)
        Mid_Button(0+dia_x,316-dia_down,12+dia_x,332-dia_down,r_d,g_d,b_d)
        Mid_Button(12+dia_x,332-dia_down,0+dia_x,348-dia_down,r_d,g_d,b_d)
        
        
    if game == True:
        fall_x = -10 + ball_catcher_x


def Basket():
    global ball_catcher_x,fall_x,Cheat_flag
    if game==True or Pause==False:
        r,g,b = 1,1,1

    if game==False:
        r,g,b = 1,0,0
    elif  Pause==True:
        r,g,b = 1,1,1


    Mid_Button(-50+ball_catcher_x,-345,50+ball_catcher_x,-345,r,g,b)
    Mid_Button(-50+ball_catcher_x,-345,-60+ball_catcher_x,-330,r,g,b)
    Mid_Button(50+ball_catcher_x,-345,60+ball_catcher_x,-330,r,g,b)
    Mid_Button(60+ball_catcher_x,-330,-60+ball_catcher_x,-330,r,g,b)



def Special_Key_Listener(key, x, y): 
    global ball_catcher_x,Speed_2,fall_x
    if game==True and Pause==False:
        if key==GLUT_KEY_LEFT:
            if -50+ball_catcher_x>=-250:
                ball_catcher_x = ball_catcher_x - Speed_2
        
        if key==GLUT_KEY_RIGHT:
            if 50+ball_catcher_x<=250:
                ball_catcher_x = ball_catcher_x + Speed_2


def Follow_the_Diamond():
    global ball_catcher_x,Speed_2,fall_x
    
    if Cheat_flag == True:
        #moving the basket to the diamond's x position
        if ball_catcher_x > fall_x + 10:  # Move left toward the diamond's x position
            ball_catcher_x = ball_catcher_x - Speed_2
        
        elif ball_catcher_x < fall_x - 10:  # Move right toward the diamond's x position
            ball_catcher_x = ball_catcher_x + Speed_2
        else:
            ball_catcher_x = fall_x

        if ball_catcher_x > 200:  
            ball_catcher_x = 200 #Rightboundary
        elif ball_catcher_x < -200:  
            ball_catcher_x = -200 #Leftboundary
    

    glutPostRedisplay()
        

def Mouse_Listener(Button, state, x, y):	
    global Pause,New_Game, Score, End, game, ball_catcher_x, dia_x,dia_down,Speed_1,Speed_2,Collision_Check,r_d,g_d,b_d,Last_time

    if Button == GLUT_LEFT_BUTTON:
        if(state == GLUT_DOWN):   
            M_X, M_Y = Converting_Coordinate(x,y)
            if M_X <= 15 and M_Y <= 345 and M_X >= -15 and M_Y >= 300 and  game==True:
                Pause = not Pause
                if Pause:
                    print("Game Paused")
                
            if M_X <= -210 and M_Y <= 345 and M_X >= -240 and M_Y >= 300:
                New_Game = True
            
            if M_X <= 245 and M_Y <= 345 and M_X >= 210 and M_Y >= 300:
                End = True
                       
    if End:
        print(f"Goodbye. Your Total score : {Score}") 
        glutLeaveMainLoop()
    
    if New_Game:
        print('Starting Over!')
        Score = 0
        Pause = True 
        New_Game = False
        End = False
         
        dia_x = random.randint(-235,235)
        r_d,g_d,b_d = random.random(),random.random(),random.random() #Random diamonds color
        ball_catcher_x = 0
        dia_down = 50 
        Speed_1 = 1
        Speed_2 = 15
        game  = True
        Collision_Check=False
        Last_time = time.time()
        

    if Button==GLUT_RIGHT_BUTTON:
        if state == GLUT_DOWN: 	
            print(x,y)
            M_X, M_Y = Converting_Coordinate(x,y)
            
    glutPostRedisplay()


def KeyboardListener(key, x, y):
    global Cheat_flag 
    if key==b"c":  
        Cheat_flag = not Cheat_flag  
        if Cheat_flag == True:
            print('Cheat Mode On')
        else:
            print('Cheat Mode Off')

    glutPostRedisplay()



def Game_Run():
    global Pause,New_Game,End,game,Score,dia_x,dia_down,ball_catcher_x,Speed_1,Speed_2,Collision_Check,r_d,g_d,b_d
    Shape_drawing()
    Basket()
    Diamond()
    #about diamond
    fall_x = -15+dia_x #x-pos of fall diamond
    fall_y = 316-dia_down
    #about basket
    currrent_x = -50+ball_catcher_x
    currrent_y = -345
    
    if fall_y<=-345 and Collision_Check==False:
        
        k = Collided(fall_x,fall_y,20,45,currrent_x,currrent_y,120,15)
        if k==True:
            Pause = False
            End = False
            New_Game = False
            Score = Score + 1
       
            r_d,g_d,b_d = random.random(),random.random(),random.random() #Random diamonds color

            print(f"Your Current Score : {Score}") 
            dia_x = random.randint(-245,245) #diamond's position changing
            dia_down = 50
            game  = True
            Speed_1 = Speed_1 + 0.20 
            

        else:
            print(f'Game Over:) Your Total Score: {Score}') 
            game = False
            Collision_Check=True
        


def Animate(): 
    global dia_down, Speed_1, Pause, game, Last_time, Cheat_flag, fall_x, ball_catcher_x
    Current_time = time.time()
    Delta = Current_time - Last_time
    Last_time = Current_time
    
    if game == True and Pause == False :
        if 350 - dia_down < -350: #y-axis bottom boundary
            dia_down = 0  
        else:
            dia_down = dia_down + (Speed_1 * Delta * 140)
            
    Follow_the_Diamond()
    
    glutPostRedisplay()



    
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(0,0,0,0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(0,0,200,	0,0,0,	0,1,0)
    glMatrixMode(GL_MODELVIEW)
    iterate()
    Game_Run()
    glutSwapBuffers()


def iterate():
    glViewport(0, 0, 500, 700)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-250, 250, -350, 350, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()


glutInit()
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(500, 700) 
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"Catch It!")
glutIdleFunc(Animate)
glutDisplayFunc(display)	
glutMouseFunc(Mouse_Listener)	
glutKeyboardFunc(KeyboardListener)
glutSpecialFunc(Special_Key_Listener)
glutMainLoop()



