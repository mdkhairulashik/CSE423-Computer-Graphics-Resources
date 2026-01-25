from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GLUT import GLUT_BITMAP_TIMES_ROMAN_24


import random
import math

#FLAGS


valid = False
Game = True
Cht_MoDe = False #For CHEAT MODE
End = False
Self_Shoot = True
fpview = False



Guli_Fired = []
Stored_EnE = [] #Storing 5 enemies
 

#Globals
totaL_eNe  = 5 #Total enemies at a time
angle = 0 #PLAYER_ANGLE 
camera_pos = (0,52,810)
Gunshot_Missed = 0 #mISSED FIres
fovY = 125
Grrid_len = 95  #grid length
total_jibon  = 5 
enm_count = 5  
EnE_MurdeR = 0 #Killing Count
pl_x ,pl_y = 0, 0 #Players position 

#Drawing Text Funct 

def Text_Draw(x, y, text, font): 
    p,q = x,y
    glColor3f(.9,.9,1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glRasterPos2f(p,q)
    for l in text:
        glutBitmapCharacter(font, ord(l))  #Character A sending
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


#[12x12] Drawiing Grid Floor
# Total = 144 tiles 
def Chesss_Board_Drawing():   
    global Grrid_len

    for m in range(12): #Rows 
        y_begin= (Grrid_len*6) - (m*Grrid_len) 

        for n in range(12): #Columns 
            x_begin = (Grrid_len*6) - (n*Grrid_len) 
            glBegin(GL_QUADS)
            #Alternate Color Select
            mn_mode= (m+n)%2 #Even checking
            if mn_mode == 0: #If even white color
                glColor3f(1, 1, 1) # white tile
            else:
                glColor3f(0.8, 0.6, 0.95) # purple tile

            glVertex3f(x_begin,y_begin,0)
            glVertex3f(x_begin - Grrid_len, y_begin, 0) 
            glVertex3f(x_begin - Grrid_len, y_begin - Grrid_len, 0)
            glVertex3f(x_begin, y_begin - Grrid_len, 0)
            glEnd()



def Walls_for_The_Gaame(): 
    global Grrid_len 
    ht = Grrid_len*1.5  #Hight of the wall

    glBegin(GL_QUADS)

    glColor3f(0, 1, 1) #upper wall sky color
    glVertex3f(-530, -530, 0)
    glVertex3f( 530, -530, 0)
    glVertex3f( 530, -530, ht)
    glVertex3f(-530, -530, ht)

    glColor3f(1, 1, 1)  #Lowwer Wall white color
    glVertex3f(-530, 530, 0)
    glVertex3f( 530, 530, 0)
    glVertex3f( 530, 530, ht)
    glVertex3f(-530, 530, ht)


    glColor3f(0, 0, 1)   #Left wall  blue color
    glVertex3f(530, -530, 0)
    glVertex3f(530,  530, 0)
    glVertex3f(530,  530, ht)
    glVertex3f(530, -530, ht)


    glColor3f(0, 1, 0)   #right wall green color
    glVertex3f(-530, -530, 0)
    glVertex3f(-530,  530, 0)
    glVertex3f(-530,  530, ht)
    glVertex3f(-530, -530, ht)
    glEnd()



def Draw_Shape(): 
    global pl_x ,pl_y, Game, angle, total_jibon, valid 

    glPushMatrix()
    glTranslatef(pl_x,pl_y,0) 
    glRotatef(angle, 0, 0, 1) 

    if Game!=True: 
        glRotatef(90,0,1,0) #player death

    #Both-leg making
    glColor3f(0, 0, 1)
    glTranslatef(0,-14,-90)
    glRotatef(180, 0, 1, 0)
    gluCylinder(gluNewQuadric(), 14, 7, 80, 9, 9) 
    #quadric, base radius, top radius, height, slices, stacks
    glColor3f(0, 0, 1)
    glTranslatef(0,-75,0)
    gluCylinder(gluNewQuadric(), 14, 7, 80, 9, 9) 

    #Body_making
    glColor3f(0.5, 0.5, 0)
    glTranslatef(0, 36, -10)
    glutSolidCube(65)

    #THE Machine Gun
    glColor3f(0.6, 0.5, 0.6)
    glTranslatef(30, 0, -40)
    glTranslatef(0, 0, 15) 
    glRotatef(90, 0, 1, 0)
    gluCylinder(gluNewQuadric(), 14, 3, 100, 9, 9) 
  

    #Handd making 

    glColor3f(1, 0.6, 0.7)  #eft hand
    glTranslatef(0, -24, 0)
    gluCylinder(gluNewQuadric(), 12, 5, 50, 9, 9) 

    glColor3f(1, 0.6, 0.7)  #Right hand
    glTranslatef(0, 52, 0)
    gluCylinder(gluNewQuadric(), 12, 5, 50, 9, 9) 


    # Head Making
    glColor3f(0, 0, 0)
    glTranslatef(39,-23, -19)
    gluSphere(gluNewQuadric(), 28, 10, 10)

    glPopMatrix()



#Making enemies for the game

def Looking_For_Sotrus(ene):
    x,y,s = ene[0],ene[1],ene[3]
    
    glPushMatrix()

    glTranslatef(x, y, 0)
    glScalef(s, s, s)

    glColor3f(1, 0, 0)  #Body
    glTranslatef(0, 0, 42)
    gluSphere(gluNewQuadric(), 42, 22, 22)

    glColor3f(0,0,0)  #HEAD 
    glTranslatef(0, 0, 46)
    gluSphere(gluNewQuadric(), 18, 12, 12)

    glPopMatrix()



def Random_Pos_Makeer():  
    global Grrid_len
    minn = int(12 * Grrid_len/2)
    #Checking if the pos cross boundary or not 

    while True:
        x,y = random.randint(-(minn-55),(minn-55)),-500
        if abs(x) > 150 or abs(y) > 150: 
            break

    return [x,y,0,1.1,.003]

#x and y positions for enemies
for m in range(totaL_eNe):   
    Stored_EnE.append(Random_Pos_Makeer()) 

#About Bullets
def Bullet_Making(): 
    global Guli_Fired,Cht_MoDe 
    glColor3f(1, 0, 0)  #RED COLOR Bullet
    for g in Guli_Fired: 
        x = g[0]
        y = g[1]
        z = g[2]

        glPushMatrix()
        glTranslatef(x,y,z)

        if Cht_MoDe is True: 
            glutSolidCube(14)
        else:
            glutSolidCube(7)

        glPopMatrix()

#Firing
def Bullet_firing():
    global Guli_Fired, Game, Gunshot_Missed, total_jibon, Stored_EnE, Cht_MoDe, valid, EnE_MurdeR 
    for bullets in Guli_Fired:
            bullets[0] = bullets[0] + bullets[3] * 12
            bullets[1] = bullets[1] + bullets[4] * 12

    l = 0 
    while l < len(Guli_Fired): 
        if abs(Guli_Fired[l][0]) >= 540 or abs(Guli_Fired[l][1]) >= 540: 
            Guli_Fired.pop(l)
            if not valid and Gunshot_Missed <= 10 and not Cht_MoDe: 
                Gunshot_Missed = Gunshot_Missed + 1  
                print(f'Missed fire : {Gunshot_Missed}') 
                # Adding missed bullets count
        else:
            l = l + 1
    
    if  total_jibon == 0 or Gunshot_Missed >= 10 : 
            Game = False 
            Stored_EnE.clear() 


#Player killed by enemies

def Player_Elimination():
    global  Gunshot_Missed, EnE_MurdeR, total_jibon, Game, pl_x, pl_y,Stored_EnE,End  

    for k in Stored_EnE: 
        d_x = pl_x - k[0] 
        d_y = pl_y - k[1]
        dis = (d_x**2 + d_y**2)**(.5) #distance

        if dis > 1:
            k[0] = k[0] + ((d_x / dis) * 0.05)
            k[1] = k[1] + ((d_y / dis) * 0.05)
        
        k[3] = k[3] + k[4]

        if k[3] <= 0.6:
            k[4] = -k[4]
        elif k[3] >= 1.4:
            k[4] = -k[4]


    if Game==True: 
        for e in Stored_EnE: 
            x = pl_x - e[0] 
            y = pl_y - e[1]
            z = 0-e[2]

            if abs(x) < 50 and abs(y) < 50 and abs(z)< 50:
                if total_jibon > 0: 
                    total_jibon = total_jibon - 1 
                    print(f"Remainig life : {total_jibon}") 
                    Stored_EnE.remove(e) 
                    Stored_EnE.append(Random_Pos_Makeer()) 
                    if total_jibon <= 0: 
                        Stored_EnE.clear() 
                        Game = False 
                        
                        break
      
    glutPostRedisplay()


#CHEAT MODE ACTIVATED
def Non_Stop_Firing():  
    global fpview, Game,angle, pl_x, pl_y,Guli_Fired,EnE_MurdeR,valid 

    if Cht_MoDe != False and Game == True:  
            angle= angle + 0.8
            angle = angle % 360
            new_angle = math.radians(angle) 
            x_dir = -math.cos(new_angle) 
            y_dir = -math.sin(new_angle) 

            b_x = pl_x + 52 * math.sin(new_angle) + x_dir * 142  
            b_y = pl_y - 52 * math.cos(new_angle) + y_dir * 142 
            b_z = 10
            Guli_Fired.append([b_x, b_y, b_z, x_dir, y_dir, 0]) 

            for l in Stored_EnE[:]: 
                distn = ((l[0] - b_x)**2 + (l[1] - b_y)**2) **(.5)
                if distn == 0:
                    continue
                dt = (x_dir * (l[0] - b_x) / distn) + ( y_dir * (l[1] - b_y) / distn)


                if distn <= 450 and dt > 0.99  :
                    d_x = l[0] - b_x
                    d_y = l[1] - b_y
                    d_z = l[2] - b_z
                    len = (d_x**2 + d_y**2 + d_z**2)**(.5)
                    if len == 0:
                        continue

                    x = d_x / len
                    y = d_y / len
                    z = d_z / len
                  
                    tempp = [b_x, b_y, b_z, x, y, z]
                    Guli_Fired.append(tempp) 

                    EnE_MurdeR = EnE_MurdeR + 1 
                    print(f'Bullet fired')

                    Stored_EnE.remove(l) 
                    
                    Stored_EnE.append(Random_Pos_Makeer())
                    break

    glutPostRedisplay()


#Enemies killing

def Sotrus_killed():   
    global Guli_Fired, EnE_MurdeR, Stored_EnE, total_jibon, Game  

    bullet_remove = []
    new_list = []

    for m in Stored_EnE:
        fired = False
        for n in Guli_Fired: 
            x = n[0] - m[0]
            y = n[1] - m[1]
            z = n[2] - m[2]

            if abs(x) <= 34 and abs(y) <= 34 and abs(z) <= 34:
                fired = True
                EnE_MurdeR = EnE_MurdeR + 1 
                print('Bullet fired')
                bullet_remove.append(n)
                break

        if not fired:
            new_list.append(m)
            
        else:
            new_list.append(Random_Pos_Makeer()) 
            

    for l in bullet_remove:
        if l in Guli_Fired: 
            Guli_Fired.remove(l) 

    Stored_EnE[:] = new_list 


#Controlling Games
def Keyboard_Listener(key, x, y):
    global pl_x, pl_y,angle,fpview,Cht_MoDe,Game, Self_Shoot,totaL_eNe,valid, EnE_MurdeR, Gunshot_Missed, total_jibon 
    speed= 5
    
    if key == b"w" and Game: 
        m = pl_x - math.cos(math.radians(angle)) * speed 
        n = pl_y -math.sin(math.radians(angle)) * speed

        if -530<=m<=530 and -530<=n<=530:
            pl_x = m 
            pl_y = n
        
    elif key == b"s" and Game: 
        m = pl_x +math.cos(math.radians(angle)) * speed 
        n = pl_y+ math.sin(math.radians(angle)) * speed
        if -530<= m<=530 and -530<=n <=530: 
             pl_x = m 
             pl_y = n
            
    elif key == b"a" and Game:
        angle = angle + 5

    elif key == b"d" and Game:
        angle= angle -5

    elif key == b"v" and Cht_MoDe and Game: 
        fpview = not fpview

    elif key == b"c" and Game: #CHEEAT MODE
        Cht_MoDe = not Cht_MoDe 

        if Cht_MoDe : 
            Non_Stop_Firing()      
        else:
            Guli_Fired.clear() 

            glutPostRedisplay()

        
    elif key == b"r" and Game!= True: #Restarting the game
        Guli_Fired.clear() 
        Stored_EnE.clear()

        for i in range(totaL_eNe):
            new = Random_Pos_Makeer() 
            Stored_EnE.append(new) 

        EnE_MurdeR = 0 
        Gunshot_Missed = 0 
        total_jibon = 5 
        Game = True 
        angle = 0
        print("Game Restarted!")
        valid = False
        glutPostRedisplay()
    
    glutPostRedisplay()


def Special_Key_Listener(key, x, y): 

    global camera_pos
    x_i, y_j, z_k = camera_pos
   
    if key == GLUT_KEY_UP:
        z_k =z_k-5
    
    if key == GLUT_KEY_DOWN:
        z_k = z_k+5

    if key == GLUT_KEY_LEFT:
        if x_i>-600:
            x_i = x_i- 5
            y_j= y_j-1
            z_k =z_k-(.25)
        
    if key == GLUT_KEY_RIGHT:
        if x_i<450:
            x_i =x_i + 5
            y_j =y_j + 1
            z_k=z_k-(.25)
        
    camera_pos = (x_i, y_j, z_k)


def _Mouse_Listener(button, state, x, y):
    global fpview,Game,angle,pl_x , pl_y, Guli_Fired 

    if Game != False:

        if  state == GLUT_DOWN and button == GLUT_RIGHT_BUTTON :
            if Game:
              fpview = not fpview

        if  state == GLUT_DOWN and button == GLUT_LEFT_BUTTON:
            new_angle = math.radians(angle) 
            x_dir = -math.cos(new_angle) 
            y_dir = -math.sin(new_angle) 
            b_x = pl_x + 52 * math.sin(new_angle) + x_dir * 142 
            b_y = pl_y - 52 * math.cos(new_angle) + y_dir * 142  
            b_z = 10
            Guli_Fired.append([b_x, b_y, b_z, x_dir, y_dir, 0]) 
        glutPostRedisplay()



def Set_Up_Camera():  
    glMatrixMode(GL_PROJECTION)  
    glLoadIdentity()  
    gluPerspective(fovY, 1.25, 0.1, 1500) 
    glMatrixMode(GL_MODELVIEW) 
    glLoadIdentity() 
    global fpview, pl_x, pl_y, angle 

    if fpview:
        n_x = pl_x - math.cos(math.radians(angle)) * 25  #Forward position
        n_y = pl_y - math.sin(math.radians(angle)) * 25
        n_z = 40
        x = pl_x - math.cos(math.radians(angle)) * 90   
        y = pl_y - math.sin(math.radians(angle)) * 90
        z = 35 #35 unit upward in z - axis
        gluLookAt(n_x, n_y, n_z, x, y, z, 
                  0, 0, 1)
        
    elif not fpview:
        x, y, z = camera_pos
        gluLookAt(x, y, z,  # Position of camera
                0, 0, 0,  # Look target
                0, 0, 1)  # Upper Vector- Z axis



def _Idle_():
    Player_Elimination()
    Sotrus_killed()
    Bullet_firing()
    Non_Stop_Firing() 
    glutPostRedisplay()



def Show_Screen():
    global  Gunshot_Missed, total_jibon, EnE_MurdeR , Stored_EnE ,Cht_MoDe    
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity() 
    glViewport(0, 0, 1000, 800)  
    Set_Up_Camera() 
    Chesss_Board_Drawing()
    Walls_for_The_Gaame()
    Draw_Shape()
    Bullet_Making()


    for k in Stored_EnE: 
        Looking_For_Sotrus(k)
   

    if Game:
        Text_Draw(10, 790, f"Life Remaining: {total_jibon}",GLUT_BITMAP_TIMES_ROMAN_24) 
        Text_Draw(10, 760, f"Current Score : {EnE_MurdeR} ",GLUT_BITMAP_TIMES_ROMAN_24) 
        if Cht_MoDe: 
            Text_Draw(10, 730, f"Bullet Missed : {0} ",GLUT_BITMAP_TIMES_ROMAN_24)
        else:
            Text_Draw(10, 730, f"Bullet Missed : {Gunshot_Missed} ",GLUT_BITMAP_TIMES_ROMAN_24) 


    else:
        Text_Draw(10, 790, f"Game Over. Your Score is {EnE_MurdeR}.",GLUT_BITMAP_TIMES_ROMAN_24) 
        Text_Draw(10, 760, f'Press [R] to RESTART',GLUT_BITMAP_TIMES_ROMAN_24)

    glutSwapBuffers()



def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  
    glutInitWindowSize(1100, 950)  
    glutInitWindowPosition(0, 0) 

    Wind_Name = glutCreateWindow(b"Enemy Killing Mission")  

    glutDisplayFunc(Show_Screen)  
    glutMouseFunc(_Mouse_Listener)
    glutSpecialFunc(Special_Key_Listener)
    glutKeyboardFunc(Keyboard_Listener) 
    
    glutIdleFunc(_Idle_)  
    glutMainLoop()  


if __name__ == "__main__":
    main()