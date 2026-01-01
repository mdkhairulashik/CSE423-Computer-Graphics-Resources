from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

          
#Window er jonno
wind__width, wind__height = 450, 450
list_for_storing = []
SpeEd = 0.1
blink_time= 2000
PauSe = False
Blink_dur=0.5
flag = False



# Generating point's coordinate
def Creating_CoordinaTe(x, y):
    global wind__width, wind__height
    k = x
    l =wind__height - y
    return ( k,l )

def Color():
    return (random.random(), random.random(), random.random())

def Direction():
    return (random.choice([-1, 1]), random.choice([-1, 1]))  



def MouSe_LisTeneR(button, state, x, y):
    global list_for_storing, PauSe, flag

    if PauSe == True:
        return
    else:
        if button == GLUT_RIGHT_BUTTON:
            if state == GLUT_DOWN:
                list_for_storing.append({
                    "Position": Creating_CoordinaTe(x, y),
                    "Color": Color(),
                    "Direction": Direction()
                    
                })
                print(list_for_storing)


        if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN :
            flag = True 
            print("Right now on Blinking State")
            glutTimerFunc(2000, change_flag, 0)
        glutPostRedisplay()
                
                
                

def Special_kEy_lisTener(key, x, y):
    global SpeEd, PauSe
    if PauSe:
        return
    if key == GLUT_KEY_DOWN:
        SpeEd = SpeEd/3
        print("SpeeD DeCreased")
    elif key == GLUT_KEY_UP:
            SpeEd =SpeEd* 3
            print('SpeEd InCreased')
    glutPostRedisplay()


def Key_Board_Listener(key, x, y):
    global PauSe
    if key == b" ":
        if PauSe ==True:
            PauSe =False
            print("UnFreezed the balls")
        elif PauSe ==False:
            PauSe =True
            print("Freezed the balls")
    glutPostRedisplay()

    

def change_flag(currFlag):
    global flag
    if flag == False:
        flag = True
        print("Back to Blinking State")
        
    else:
        print("Back to Unblinking State")
        
    glutPostRedisplay()

def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def sHow__Screen():
    global list_for_storing, flag, SpeEd
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    glColor3f(1.0, 1.0, 1.0)
    

    
    if len(list_for_storing) > 0:
        index=0
        while index < len(list_for_storing):
            k = list_for_storing[index]
            a, b = k["Position"]
            glPointSize(6.0)
            glBegin(GL_POINTS)
            index= index+1
            if flag is True:
                glColor3f(0, 0, 0)
#Generating new points
            elif flag is False:
                glColor3f(k["Color"][0], k["Color"][1], k["Color"][2])
            glVertex2f(a, b)
            glEnd()
    glutSwapBuffers()


def animate():   
    glutPostRedisplay()
    global list_for_storing, SpeEd, wind__width, wind__height, PauSe
    
    if PauSe is False:
        index1=0
        while index1 < len(list_for_storing):
            point = list_for_storing[index1]
            index1 = index1 +1
            x, y = point["Position"]
            diRection_x, diRection_y = point["Direction"]
        # Updating  directions for new point's generation
            x += (diRection_x * SpeEd)
            y += (diRection_y * SpeEd)
        # Bouncing points direction 
            if x > wind__width or x < 0 :
                point["Direction"] = (-diRection_x, diRection_y)
            if y > wind__height or y < 0:
                point["Direction"] = (diRection_x, -diRection_y)

            point["Position"] = (x, y)



glutInit()
glutInitWindowSize(450, 450)
glutInitWindowPosition(0, 0)
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)
Wind_name = glutCreateWindow(b"An AmaZing BoX")
glutIdleFunc(animate)
glutDisplayFunc(sHow__Screen)
glutSpecialFunc(Special_kEy_lisTener)
glutKeyboardFunc(Key_Board_Listener)
glutMouseFunc(MouSe_LisTeneR)
glutMainLoop()