from OpenGL.GL import*
from OpenGL.GLUT import*
from OpenGL.GLU import*
import random

asman  = 0.6
barish_ka_Speed = 130
barish_ka_angle = 0
#bg



def Interface():
    global asman   #left asman
    glBegin(GL_TRIANGLES)
    glColor3f(asman,asman,2*asman)
    glVertex2d(-266,35)
    glVertex2d(266,266)
    glVertex2d(-266,266)
    glEnd()

    glBegin(GL_TRIANGLES)   #right asman
    glColor3f(asman,asman,2*asman)
    glVertex2d(266,35)
    glVertex2d(266,266)
    glVertex2d(-266,266)
    glEnd()


    #Gach er niche bose thakte chai
    # first tree
    glPointSize(21) 
    glBegin(GL_POINTS)
    glColor3f(.05,.3,.05)
    glVertex2f(0,51) #gach er gora
    glEnd()
    
    glBegin(GL_TRIANGLES)
    glColor3f(.5,5,.06)
    glVertex2d(0,94) #gach er matha
    glVertex2d(-42,62)
    glVertex2d(42,62)
    glEnd()



    #tree-2 
    glPointSize(21) 
    glBegin(GL_POINTS)  
    glColor3f(.05,.3,.05)
    glVertex2f(55,60) 
    glEnd()


    glBegin(GL_TRIANGLES)
    glColor3f(.05,4,.06)
    glVertex2d(95,150)   #gach er matha 
    glVertex2d(-62,82)  #gach er bam ta 
    glVertex2d(82,180)    #gach er dan ta
    glEnd()

   #tree-3
    glPointSize(21) 
    glBegin(GL_POINTS)  
    
    glColor3f(.05,.3,.05) 
    glVertex2f(85,60) 
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(.05,4,.06)
    glVertex2d(185 ,250)   #gach er matha 
    glVertex2d(70,60)  #gach er bam ta 
    glVertex2d(102,200)    #gach er dan ta
    glEnd()




    #amr_vanga_ghr

    glBegin(GL_TRIANGLES)
    glColor3f(0.518, 0.819, 0.923)  #roof er right
    glVertex2d(115,0)
    glVertex2d(75,50)
    glVertex2d(-115,0)
    glEnd()

    glBegin(GL_TRIANGLES)  #roof er left
    glColor3f(.8,0.6, 1)
    glVertex2d(-115,0)
    glVertex2d(-75,50)
    glVertex2d(75,50)
    glEnd()

    glBegin(GL_TRIANGLES) #ghr er body er right
    glColor3f(0.0,0.0, 1.0)
    glVertex2d(80,0)
    glVertex2d(-80,-70)
    glVertex2d(80,-70)
    glEnd()

    glBegin(GL_TRIANGLES)   #ghr er body er left
    glColor3f(0.0,0.0, 1.0)
    glVertex2d(-80,0)
    glVertex2d(-80,-70)
    glVertex2d(80,0)
    glEnd()

    

    #dorwaja
    glBegin(GL_TRIANGLES)  #left
    glColor3f(0.5, 0.35, 0.05)
    glVertex2d(-15,-15)
    glVertex2d(-15,-70)
    glVertex2d(15,-15)
    glEnd()

    glBegin(GL_TRIANGLES)   #right
    glColor3f(0.6, 0.45, 0.08)
    glVertex2d(-15,-70)
    glVertex2d(15,-70)
    glVertex2d(15,-15)
    glEnd()



    #windows
    glPointSize(21)
    glBegin(GL_POINTS)
    glColor3f(0.5, 0.35, 0.05)
    glVertex2f(-48,-42)
    glEnd()

    glPointSize(21)
    glBegin(GL_POINTS)
    glColor3f(0.6, 0.45, 0.08)
    glVertex2f(50,-42)
    glEnd()

    

    #ghor er siri

    
    glBegin(GL_TRIANGLES)
    glColor3f(0.2,0.2,0.2)
    glVertex2d(-95,-75)
    glVertex2d(90,-65)
    glVertex2d(95,-85)
    
    
    glEnd()

    glBegin(GL_TRIANGLES)
    glColor3f(0.2,0.2,0.2)
    glVertex2d(90,-75)
    glVertex2d(-95,-65) 
    glVertex2d(-90,-80)
    
    
    glEnd()


def keyboard__Listener(key_button, x, y):
    global asman
    if key_button== b'a':
        asman= asman + 0.4
        if asman>.4:
            asman = .4 
        print("Alo Barao")

    if key_button==b'o':
        asman=asman-0.08
        print("Alo koramo")

    glutPostRedisplay()



def special_Key_Listener(key_button, x, y):
    global barish_ka_angle
    if key_button==GLUT_KEY_LEFT:
        barish_ka_angle=barish_ka_angle - .6
        if barish_ka_angle<0:
            print('Bristy porbe bam side e')

    if key_button==GLUT_KEY_RIGHT:
        barish_ka_angle=barish_ka_angle + .6
        if barish_ka_angle>0:
            print('Bristy porbe dan side e')

    glutPostRedisplay()
 


def bristir_history():
    global barish_ka_Speed,barish_ka_angle #
    m=1
    while m<45:
        glColor3f(1.0, 1.0, 1.0)
        glLineWidth(1.5)
        glBegin(GL_LINES)
        position = random.uniform(-260, 260)
        barish_ka_Speed = random.uniform(-260, 260)
        glVertex2f(position, barish_ka_Speed)
        glVertex2f(position+barish_ka_angle, barish_ka_Speed - 25)
        glEnd()
        m+=1
        


def animate():
    glutPostRedisplay()


def init():
    glClearColor(0,0,0,0)
    glLoadIdentity()
    glMatrixMode(GL_PROJECTION)
    gluPerspective(103,	.8,	.8,	990.0)


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(1.0, 0.5, 0.5,0.5);	
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(0,0,190,	0,0,0,	0,1,0)
    glMatrixMode(GL_MODELVIEW)  
    Interface()
    bristir_history()
    glutSwapBuffers()


    
   

glutInit()
glutInitWindowSize(450,450)
glutInitWindowPosition(0,0)
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH) 

Wind_name = glutCreateWindow(b"Amar vanga ghor")

init()  
glutKeyboardFunc(keyboard__Listener)	
glutIdleFunc(animate)
glutSpecialFunc(special_Key_Listener)
glutDisplayFunc(display)
glutMainLoop()		
