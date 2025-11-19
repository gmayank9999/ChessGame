import pygame
from board.chessboard import board
import math
from pieces.nullpiece import nullpiece
from pieces.queen import queen
from pieces.rook import rook
from pieces.knight import knight
from pieces.bishop import bishop
from player.AI import AI
import copy

from board.move import move



pygame.init()
gamedisplay= pygame.display.set_mode((800,800))
pygame.display.set_caption("Chess Game - AI Edition")
clock=pygame.time.Clock()

chessBoard=board()
chessBoard.createboard()
chessBoard.printboard()
movex=move()
ai=AI()

allTiles= []
allpieces=[]

######################
# Modern Color Scheme
######################
# Background colors
DARK_BG = (30, 30, 35)
LIGHT_BG = (45, 45, 50)
# Board colors
BOARD_LIGHT = (240, 217, 181)  # Classic light square
BOARD_DARK = (181, 136, 99)    # Classic dark square
BOARD_HIGHLIGHT = (255, 255, 0, 100)  # Yellow highlight
# Button colors
BUTTON_PRIMARY = (76, 175, 80)
BUTTON_SECONDARY = (33, 150, 243)
BUTTON_HOVER = (56, 142, 60)
BUTTON_SECONDARY_HOVER = (25, 118, 210)
# Text colors
TEXT_WHITE = (255, 255, 255)
TEXT_GOLD = (255, 215, 0)
TEXT_DARK = (50, 50, 50)
# Move indicator
MOVE_HIGHLIGHT = (124, 252, 0, 150)  # Green highlight
MOVE_DOT = (50, 50, 50, 180)

# Fonts
try:
    title_font = pygame.font.Font(None, 72)
    button_font = pygame.font.Font(None, 36)
    text_font = pygame.font.Font(None, 32)
    small_font = pygame.font.Font(None, 24)
except:
    title_font = pygame.font.SysFont('arial', 72, bold=True)
    button_font = pygame.font.SysFont('arial', 36, bold=True)
    text_font = pygame.font.SysFont('arial', 32)
    small_font = pygame.font.SysFont('arial', 24)

# Menu texts
text = title_font.render('CHESS', True, TEXT_GOLD)
text1 = button_font.render('VS AI', True, TEXT_WHITE)
text2 = button_font.render('2 PLAYER', True, TEXT_WHITE)
text3 = text_font.render('Black won by checkmate!', True, TEXT_GOLD)
text4 = text_font.render('White won by checkmate!', True, TEXT_GOLD)
text5 = text_font.render('Stalemate!', True, TEXT_GOLD)

textRect = text.get_rect()
textRect1 = text1.get_rect()
textRect2 = text2.get_rect()
textRect3 = text3.get_rect()
textRect4 = text4.get_rect()
textRect5 = text5.get_rect()
textRect.center = (400, 150)
textRect1.center = (200, 400)
textRect2.center = (600, 400)
textRect3.center = (400, 350)
textRect4.center = (400, 350)
textRect5.center = (400, 350)





saki=''

quitgame=False

def draw_gradient_rect(surface, color1, color2, rect, vertical=True):
    """Draw a gradient rectangle"""
    if vertical:
        for i in range(rect[3]):
            ratio = i / rect[3]
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (rect[0], rect[1] + i), (rect[0] + rect[2], rect[1] + i))
    else:
        for i in range(rect[2]):
            ratio = i / rect[2]
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (rect[0] + i, rect[1]), (rect[0] + i, rect[1] + rect[3]))

def draw_button(surface, x, y, width, height, text, text_rect, base_color, hover_color, mouse_pos):
    """Draw a modern button with hover effect"""
    button_rect = pygame.Rect(x, y, width, height)
    is_hover = button_rect.collidepoint(mouse_pos)
    
    # Draw button with gradient
    if is_hover:
        draw_gradient_rect(surface, hover_color, base_color, [x, y, width, height])
        pygame.draw.rect(surface, TEXT_WHITE, [x, y, width, height], 3)
    else:
        draw_gradient_rect(surface, base_color, hover_color, [x, y, width, height])
        pygame.draw.rect(surface, TEXT_WHITE, [x, y, width, height], 2)
    
    # Draw text
    surface.blit(text, text_rect)
    return button_rect, is_hover

while not quitgame:
    mouse_pos = pygame.mouse.get_pos()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quitgame= True
            pygame.quit()
            quit()

    # Draw background with gradient
    draw_gradient_rect(gamedisplay, DARK_BG, LIGHT_BG, [0, 0, 800, 800])
    
    # Draw title
    gamedisplay.blit(text, textRect)
    
    # Draw subtitle
    subtitle = small_font.render('Choose Your Game Mode', True, TEXT_WHITE)
    subtitle_rect = subtitle.get_rect(center=(400, 220))
    gamedisplay.blit(subtitle, subtitle_rect)
    
    # Draw buttons with hover effects
    button1_rect, hover1 = draw_button(gamedisplay, 100, 350, 200, 100, text1, textRect1, 
                                       BUTTON_PRIMARY, BUTTON_HOVER, mouse_pos)
    button2_rect, hover2 = draw_button(gamedisplay, 500, 350, 200, 100, text2, textRect2, 
                                       BUTTON_SECONDARY, BUTTON_SECONDARY_HOVER, mouse_pos)

    if event.type==pygame.MOUSEBUTTONDOWN:
        coord = pygame.mouse.get_pos()
        if button1_rect.collidepoint(coord):
            saki='ai'
            quitgame=True
        if button2_rect.collidepoint(coord):
            saki='2 player'
            quitgame=True

    pygame.display.update()
    clock.tick(60)






def square(x,y,w,h,color):
    # Draw square with border
    pygame.draw.rect(gamedisplay, color, [x, y, w, h])
    pygame.draw.rect(gamedisplay, TEXT_DARK, [x, y, w, h], 1)
    allTiles.append([color, [x,y,w,h]])

def drawchesspieces():
    xpos= 0
    ypos= 0
    color= 0
    width= 100
    height= 100
    number=0
    
    # Clear previous tiles and pieces
    allTiles.clear()
    allpieces.clear()
    
    # Draw board background
    pygame.draw.rect(gamedisplay, DARK_BG, [0, 0, 800, 800])

    for rows in range(8):
        for column in range(8):
            # Alternate colors for chess board pattern
            if (rows + column) % 2 == 0:
                square(xpos, ypos, width, height, BOARD_LIGHT)
            else:
                square(xpos, ypos, width, height, BOARD_DARK)
            
            # Draw coordinates on the board
            if rows == 7:  # Bottom row - numbers (1-8)
                coord_text = small_font.render(str(column + 1), True, TEXT_DARK if (rows + column) % 2 == 0 else TEXT_WHITE)
                gamedisplay.blit(coord_text, (xpos + width - 20, ypos + height - 20))
            if column == 0:  # Left column - letters (a-h)
                coord_text = small_font.render(chr(97 + rows), True, TEXT_DARK if (rows + column) % 2 == 0 else TEXT_WHITE)
                gamedisplay.blit(coord_text, (xpos + 5, ypos + 5))
            
            # Load and draw pieces
            if not chessBoard.gameTiles[rows][column].pieceonTile.tostring() == "-":
                img = pygame.image.load("./chessart/"
                                        + chessBoard.gameTiles[rows][column].pieceonTile.alliance[0].upper()
                                        + chessBoard.gameTiles[rows][column].pieceonTile.tostring().upper()
                                        + ".png")
                img = pygame.transform.scale(img, (100, 100))
                allpieces.append([img, [xpos, ypos], chessBoard.gameTiles[rows][column].pieceonTile])

            xpos += 100
            color += 1
            number += 1

        color += 1
        xpos = 0
        ypos += 100
    
    # Draw all pieces
    for img in allpieces:
        gamedisplay.blit(img[0], img[1])

drawchesspieces()


def updateposition(x,y):
    a=x*8
    b=a+y
    return b

def givecolour(x,y):

    if y%2==0:
        if x%2==0:
            return [143,155,175]
        else:
            return [66,134,244]

    else:
        if x%2==0:
            return [66,134,244]
        else:
            return[143,155,175]




if saki=='2 player':

    moves=[]
    enpassant=[]
    promote=[]
    promotion=False
    turn=0

    array=[]
    quitgame=False

    while not quitgame:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                quitgame= True
                pygame.quit()
                quit()

            if movex.checkw(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                array=movex.movesifcheckedw(chessBoard.gameTiles)
                if len(array)==0:
                    saki='end1'
                    quitgame=True

            if movex.checkb(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                array=movex.movesifcheckedb(chessBoard.gameTiles)
                if len(array)==0:
                    saki='end2'
                    quitgame=True


            if movex.checkb(chessBoard.gameTiles)[0]=='notchecked' and turn%2==1 and len(moves)==0 :
                check=False
                for x in range(8):
                    for y in range(8):
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='Black' and turn%2==1:
                            moves1=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                            lx1=movex.pinnedb(chessBoard.gameTiles,moves1,y,x)
                            if len(lx1)==0:
                                continue
                            else:
                                check=True
                            if check==True:
                                break
                    if check==True:
                        break


                if check==False:
                    saki='end3'
                    quitgame=True

            if movex.checkw(chessBoard.gameTiles)[0]=='notchecked' and turn%2==0 and len(moves)==0 :
                check=False
                for x in range(8):
                    for y in range(8):
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='White' and turn%2==0:
                            moves1=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                            lx1=movex.pinnedw(chessBoard.gameTiles,moves1,y,x)
                            if len(lx1)==0:
                                continue
                            else:
                                check=True
                            if check==True:
                                break
                    if check==True:
                        break


                if check==False:
                    saki='end3'
                    quitgame=True

                                









            if event.type==pygame.MOUSEBUTTONDOWN:
                if movex.checkw(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                    array=movex.movesifcheckedw(chessBoard.gameTiles)
                    coord=pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    mx=[]
                    ma=[]
                    for move in array:
                        if(move[1]==m and move[0]==n):
                            mx_pos = move[3]*100
                            my_pos = move[2]*100
                            ma=[move[2],move[3]]
                            moves.append(ma)
                            # Draw modern move indicator
                            highlight_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
                            pygame.draw.rect(highlight_surface, (124, 252, 0, 100), (0, 0, 100, 100))
                            pygame.draw.rect(highlight_surface, (50, 205, 50, 200), (0, 0, 100, 100), 3)
                            gamedisplay.blit(highlight_surface, (mx_pos, my_pos))
                            x=move[1]
                            y=move[0]
                    break

                if movex.checkb(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                    array=movex.movesifcheckedb(chessBoard.gameTiles)
                    coord=pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    mx=[]
                    ma=[]
                    for move in array:
                        if(move[1]==m and move[0]==n):
                            mx_pos = move[3]*100
                            my_pos = move[2]*100
                            ma=[move[2],move[3]]
                            moves.append(ma)
                            # Draw modern move indicator
                            highlight_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
                            pygame.draw.rect(highlight_surface, (124, 252, 0, 100), (0, 0, 100, 100))
                            pygame.draw.rect(highlight_surface, (50, 205, 50, 200), (0, 0, 100, 100), 3)
                            gamedisplay.blit(highlight_surface, (mx_pos, my_pos))
                            x=move[1]
                            y=move[0]
                    break

                if not len(promote)==0:
                    coord = pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    if  chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile.alliance=='Black':
                        for i in range(len(promote)):
                            if i==4:
                                turn=turn-1
                                break
                            if promote[i][0]==n and promote[i][1]==m:
                                if i==0:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=queen('Black',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==1:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=rook('Black',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==2:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=knight('Black',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==3:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=bishop('Black',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break

                    if  chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile.alliance=='White':
                        for i in range(len(promote)):
                            if i==4:
                                turn=turn-1
                                break
                            if promote[i][0]==n and promote[i][1]==m:
                                if i==0:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=queen('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==1:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=rook('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==2:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=knight('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==3:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=bishop('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break

                    allTiles.clear()
                    allpieces.clear()
                    chessBoard.printboard()
                    drawchesspieces()
                    promote=[]
                    promotion=False







                if not len(moves)==0:
                    coord = pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    for move in moves:
                        if move[0]==n and move[1]==m:
                            turn=turn+1
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' or chessBoard.gameTiles[y][x].pieceonTile.tostring()=='R' or chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' or chessBoard.gameTiles[y][x].pieceonTile.tostring()=='r':
                                chessBoard.gameTiles[y][x].pieceonTile.moved=True


                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' and m==x+2:
                                chessBoard.gameTiles[y][x+1].pieceonTile=chessBoard.gameTiles[y][x+3].pieceonTile
                                s=updateposition(y,x+1)
                                chessBoard.gameTiles[y][x+1].pieceonTile.position=s
                                chessBoard.gameTiles[y][x+3].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' and m==x-2:
                                chessBoard.gameTiles[y][x-1].pieceonTile=chessBoard.gameTiles[y][0].pieceonTile
                                s=updateposition(y,x-1)
                                chessBoard.gameTiles[y][x-1].pieceonTile.position=s
                                chessBoard.gameTiles[y][0].pieceonTile=nullpiece()

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' and m==x+2:
                                chessBoard.gameTiles[y][x+1].pieceonTile=chessBoard.gameTiles[y][x+3].pieceonTile
                                s=updateposition(y,x+1)
                                chessBoard.gameTiles[y][x+1].pieceonTile.position=s
                                chessBoard.gameTiles[y][x+3].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' and m==x-2:
                                chessBoard.gameTiles[y][x-1].pieceonTile=chessBoard.gameTiles[y][0].pieceonTile
                                s=updateposition(y,x-1)
                                chessBoard.gameTiles[y][x-1].pieceonTile.position=s
                                chessBoard.gameTiles[y][0].pieceonTile=nullpiece()



                            if not len(enpassant)==0:
                                chessBoard.gameTiles[enpassant[0]][enpassant[1]].pieceonTile.enpassant=False
                                enpassant=[]
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and x+1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x+1].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and x-1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x-1].pieceonTile=nullpiece()

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and x+1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x+1].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and x-1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x-1].pieceonTile=nullpiece()

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and n==y-2:
                                chessBoard.gameTiles[y][x].pieceonTile.enpassant=True
                                enpassant=[n,m]

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and n==y+2:
                                chessBoard.gameTiles[y][x].pieceonTile.enpassant=True
                                enpassant=[n,m]

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and y==6:
                                promotion=True

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and y==1:
                                promotion=True


                            if promotion==False:

                                chessBoard.gameTiles[n][m].pieceonTile=chessBoard.gameTiles[y][x].pieceonTile
                                chessBoard.gameTiles[y][x].pieceonTile=nullpiece()
                                s=updateposition(n,m)
                                chessBoard.gameTiles[n][m].pieceonTile.position=s
                    if promotion==False:
                        allTiles.clear()
                        allpieces.clear()
                        chessBoard.printboard()
                        drawchesspieces()
                        moves=[]

                    if promotion==True:
                        if  chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and x==7 and y==6:
                            pygame.draw.rect(gamedisplay,(255,255,255),[x*100-100,(y*100)-200,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/BQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/BR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/BN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/BB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100-100,(y*100)-200])
                            gamedisplay.blit(imgx1,[(x*100),(y*100)-200])
                            gamedisplay.blit(imgx2,[x*100-100,(y*100)-100])
                            gamedisplay.blit(imgx3,[(x*100),(y*100)-100])
                            promote=[[y-2,x-1],[y-2,x],[y-1,x],[y-1,x],[m,n],[y,x]]

                        elif chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P':
                            pygame.draw.rect(gamedisplay,(255,255,255),[x*100,(y*100)-200,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/BQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/BR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/BN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/BB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100,(y*100)-200])
                            gamedisplay.blit(imgx1,[(x*100)+100,(y*100)-200])
                            gamedisplay.blit(imgx2,[x*100,(y*100)-100])
                            gamedisplay.blit(imgx3,[(x*100)+100,(y*100)-100])
                            promote=[[y-2,x],[y-2,x+1],[y-1,x],[y-1,x+1],[m,n],[y,x]]

                        elif  chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and x==7 and y==1:
                            pygame.draw.rect(gamedisplay,(0,0,0),[x*100-100,(y*100)+100,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/WQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/WR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/WN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/WB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100-100,(y*100)+200])
                            gamedisplay.blit(imgx1,[(x*100),(y*100)+200])
                            gamedisplay.blit(imgx2,[x*100-100,(y*100)+100])
                            gamedisplay.blit(imgx3,[(x*100),(y*100)+100])
                            promote=[[y+2,x-1],[y+2,x],[y+1,x],[y+1,x],[m,n],[y,x]]

                        elif chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p':
                            pygame.draw.rect(gamedisplay,(0,0,0),[x*100,(y*100)+100,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/WQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/WR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/WN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/WB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100,(y*100)+200])
                            gamedisplay.blit(imgx1,[(x*100)+100,(y*100)+200])
                            gamedisplay.blit(imgx2,[x*100,(y*100)+100])
                            gamedisplay.blit(imgx3,[(x*100)+100,(y*100)+100])
                            promote=[[y+2,x],[y+2,x+1],[y+1,x],[y+1,x+1],[m,n],[y,x]]










                else:
                    drawchesspieces()
                    coords = pygame.mouse.get_pos()
                    x=math.floor(coords[0]/100)
                    y=math.floor(coords[1]/100)
                    mx=[]
                    if(not chessBoard.gameTiles[y][x].pieceonTile.tostring()=='-'):
                        moves=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K'):
                            ax=movex.castlingb(chessBoard.gameTiles)
                            if not len(ax)==0:
                                for l in ax:
                                    if l=='ks':
                                        moves.append([0,6])
                                    if l=='qs':
                                        moves.append([0,2])
                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k'):
                            ax=movex.castlingw(chessBoard.gameTiles)
                            if not len(ax)==0:
                                for l in ax:
                                    if l=='ks':
                                        moves.append([7,6])
                                    if l=='qs':
                                        moves.append([7,2])
                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P'):
                            ay=movex.enpassantb(chessBoard.gameTiles,y,x)
                            if not len(ay)==0:
                                if ay[1]=='r':
                                    moves.append([y+1,x+1])
                                else:
                                    moves.append([y+1,x-1])

                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p'):
                            ay=movex.enpassantb(chessBoard.gameTiles,y,x)
                            if not len(ay)==0:
                                if ay[1]=='r':
                                    moves.append([y-1,x+1])
                                else:
                                    moves.append([y-1,x-1])


                    if chessBoard.gameTiles[y][x].pieceonTile.alliance=='Black':
                        lx=movex.pinnedb(chessBoard.gameTiles,moves,y,x)
                    if chessBoard.gameTiles[y][x].pieceonTile.alliance=='White':
                        lx=movex.pinnedw(chessBoard.gameTiles,moves,y,x)
                    moves=lx

                    if turn%2==0:
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='Black':
                            moves=[]
                    else:
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='White':
                            moves=[]


                    # Draw modern move indicators
                    for move_pos in moves:
                        mx = move_pos[1] * 100
                        my = move_pos[0] * 100
                        # Draw a semi-transparent highlight
                        highlight_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
                        pygame.draw.rect(highlight_surface, (124, 252, 0, 100), (0, 0, 100, 100))
                        pygame.draw.rect(highlight_surface, (50, 205, 50, 200), (0, 0, 100, 100), 3)
                        gamedisplay.blit(highlight_surface, (mx, my))
                        # Draw a dot in the center if it's an empty square
                        if chessBoard.gameTiles[move_pos[0]][move_pos[1]].pieceonTile.tostring() == "-":
                            pygame.draw.circle(gamedisplay, (50, 205, 50), (mx + 50, my + 50), 15)
                        else:
                            # Draw border for capture moves
                            pygame.draw.rect(gamedisplay, (255, 0, 0), (mx, my, 100, 100), 4)









        for img in allpieces:
            gamedisplay.blit(img[0],img[1])




        pygame.display.update()
        clock.tick(60)

if saki=='ai':

    moves=[]
    enpassant=[]
    promote=[]
    promotion=False
    turn=0

    array=[]
    quitgame=False

    while not quitgame:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                quitgame= True
                pygame.quit()
                quit()


            if movex.checkw(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                array=movex.movesifcheckedw(chessBoard.gameTiles)
                if len(array)==0:
                    saki='end1'
                    quitgame=True
                    break

            if movex.checkb(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                array=movex.movesifcheckedb(chessBoard.gameTiles)
                if len(array)==0:
                    saki='end2'
                    quitgame=True
                    break


            if movex.checkb(chessBoard.gameTiles)[0]=='notchecked' and turn%2==1 and len(moves)==0 :
                check=False
                for x in range(8):
                    for y in range(8):
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='Black' and turn%2==1:
                            moves1=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                            lx1=movex.pinnedb(chessBoard.gameTiles,moves1,y,x)
                            if len(lx1)==0:
                                continue
                            else:
                                check=True
                            if check==True:
                                break
                    if check==True:
                        break


                if check==False:
                    saki='end3'
                    quitgame=True
                    break

            if movex.checkw(chessBoard.gameTiles)[0]=='notchecked' and turn%2==0 and len(moves)==0 :
                check=False
                for x in range(8):
                    for y in range(8):
                        if chessBoard.gameTiles[y][x].pieceonTile.alliance=='White' and turn%2==0:
                            moves1=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                            lx1=movex.pinnedw(chessBoard.gameTiles,moves1,y,x)
                            if len(lx1)==0:
                                continue
                            else:
                                check=True
                            if check==True:
                                break
                    if check==True:
                        break


                if check==False:
                    saki='end3'
                    quitgame=True





            if not turn%2==0 and promotion==False:

                turn=turn+1
                sc=copy.deepcopy(chessBoard.gameTiles)
                y,x,fx,fy=ai.evaluate(sc)
                m=fy
                n=fx
                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' or chessBoard.gameTiles[y][x].pieceonTile.tostring()=='R':
                    chessBoard.gameTiles[y][x].pieceonTile.moved=True

                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' and m==x+2:
                    chessBoard.gameTiles[y][x+1].pieceonTile=chessBoard.gameTiles[y][x+3].pieceonTile
                    s=updateposition(y,x+1)
                    chessBoard.gameTiles[y][x+1].pieceonTile.position=s
                    chessBoard.gameTiles[y][x+3].pieceonTile=nullpiece()
                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='K' and m==x-2:
                    chessBoard.gameTiles[y][x-1].pieceonTile=chessBoard.gameTiles[y][0].pieceonTile
                    s=updateposition(y,x-1)
                    chessBoard.gameTiles[y][x-1].pieceonTile.position=s
                    chessBoard.gameTiles[y][0].pieceonTile=nullpiece()


                if not len(enpassant)==0:
                    chessBoard.gameTiles[enpassant[0]][enpassant[1]].pieceonTile.enpassant=False
                    enpassant=[]
                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and x+1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                    chessBoard.gameTiles[y][x+1].pieceonTile=nullpiece()
                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and x-1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                    chessBoard.gameTiles[y][x-1].pieceonTile=nullpiece()

                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and n==y+2:
                    chessBoard.gameTiles[y][x].pieceonTile.enpassant=True
                    enpassant=[n,m]

                if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P' and y+1==n and y==6:
                    promotion=True


                if promotion==False:

                    chessBoard.gameTiles[n][m].pieceonTile=chessBoard.gameTiles[y][x].pieceonTile
                    chessBoard.gameTiles[y][x].pieceonTile=nullpiece()
                    s=updateposition(n,m)
                    chessBoard.gameTiles[n][m].pieceonTile.position=s
                    allTiles.clear()
                    allpieces.clear()
                    chessBoard.printboard()
                    drawchesspieces()
                    moves=[]

                if promotion==True:

                    if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='P':
                        chessBoard.gameTiles[y][x].pieceonTile=nullpiece()
                        chessBoard.gameTiles[n][m].pieceonTile=queen('Black',updateposition(n,m))
                        allTiles.clear()
                        allpieces.clear()
                        chessBoard.printboard()
                        drawchesspieces()
                        moves=[]
                        promote=[]
                        promotion=False






            if event.type==pygame.MOUSEBUTTONDOWN:
                if movex.checkw(chessBoard.gameTiles)[0]=='checked' and len(moves)==0 :
                    array=movex.movesifcheckedw(chessBoard.gameTiles)
                    coord=pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    mx=[]
                    ma=[]
                    for move in array:
                        if(move[1]==m and move[0]==n):
                            mx_pos = move[3]*100
                            my_pos = move[2]*100
                            ma=[move[2],move[3]]
                            moves.append(ma)
                            # Draw modern move indicator
                            highlight_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
                            pygame.draw.rect(highlight_surface, (124, 252, 0, 100), (0, 0, 100, 100))
                            pygame.draw.rect(highlight_surface, (50, 205, 50, 200), (0, 0, 100, 100), 3)
                            gamedisplay.blit(highlight_surface, (mx_pos, my_pos))
                            x=move[1]
                            y=move[0]
                    break

                if not len(promote)==0:
                    coord = pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    if  chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile.alliance=='White':
                        for i in range(len(promote)):
                            if i==4:
                                turn=turn-1
                                break
                            if promote[i][0]==n and promote[i][1]==m:
                                if i==0:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=queen('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==1:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=rook('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==2:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=knight('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break
                                if i==3:
                                    chessBoard.gameTiles[promote[4][1]][promote[4][0]].pieceonTile=bishop('White',updateposition(promote[4][1],promote[4][0]))
                                    chessBoard.gameTiles[promote[5][0]][promote[5][1]].pieceonTile=nullpiece()
                                    break

                    allTiles.clear()
                    allpieces.clear()
                    chessBoard.printboard()
                    drawchesspieces()
                    promote=[]
                    promotion=False







                if not len(moves)==0:
                    coord = pygame.mouse.get_pos()
                    m=math.floor(coord[0]/100)
                    n=math.floor(coord[1]/100)
                    for move in moves:
                        if move[0]==n and move[1]==m:
                            turn=turn+1
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' or chessBoard.gameTiles[y][x].pieceonTile.tostring()=='r':
                                chessBoard.gameTiles[y][x].pieceonTile.moved=True



                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' and m==x+2:
                                chessBoard.gameTiles[y][x+1].pieceonTile=chessBoard.gameTiles[y][x+3].pieceonTile
                                s=updateposition(y,x+1)
                                chessBoard.gameTiles[y][x+1].pieceonTile.position=s
                                chessBoard.gameTiles[y][x+3].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k' and m==x-2:
                                chessBoard.gameTiles[y][x-1].pieceonTile=chessBoard.gameTiles[y][0].pieceonTile
                                s=updateposition(y,x-1)
                                chessBoard.gameTiles[y][x-1].pieceonTile.position=s
                                chessBoard.gameTiles[y][0].pieceonTile=nullpiece()



                            if not len(enpassant)==0:
                                chessBoard.gameTiles[enpassant[0]][enpassant[1]].pieceonTile.enpassant=False
                                enpassant=[]

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and x+1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x+1].pieceonTile=nullpiece()
                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and x-1==m and chessBoard.gameTiles[n][m].pieceonTile.tostring()=='-':
                                chessBoard.gameTiles[y][x-1].pieceonTile=nullpiece()

                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and n==y-2:
                                chessBoard.gameTiles[y][x].pieceonTile.enpassant=True
                                enpassant=[n,m]


                            if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and y-1==n and y==1:
                                promotion=True



                            if promotion==False:

                                chessBoard.gameTiles[n][m].pieceonTile=chessBoard.gameTiles[y][x].pieceonTile
                                chessBoard.gameTiles[y][x].pieceonTile=nullpiece()
                                s=updateposition(n,m)
                                chessBoard.gameTiles[n][m].pieceonTile.position=s
                    if promotion==False:
                        allTiles.clear()
                        allpieces.clear()
                        chessBoard.printboard()
                        drawchesspieces()
                        moves=[]

                    if promotion==True:




                        if  chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p' and x==7 and y==1:
                            pygame.draw.rect(gamedisplay,(0,0,0),[x*100-100,(y*100)+100,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/WQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/WR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/WN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/WB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100-100,(y*100)+200])
                            gamedisplay.blit(imgx1,[(x*100),(y*100)+200])
                            gamedisplay.blit(imgx2,[x*100-100,(y*100)+100])
                            gamedisplay.blit(imgx3,[(x*100),(y*100)+100])
                            promote=[[y+2,x-1],[y+2,x],[y+1,x],[y+1,x],[m,n],[y,x]]

                        elif chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p':
                            pygame.draw.rect(gamedisplay,(0,0,0),[x*100,(y*100)+100,200,200])
                            imgx=pygame.transform.scale(pygame.image.load("./chessart/WQ.png",), (100,100))
                            imgx1=pygame.transform.scale(pygame.image.load("./chessart/WR.png",), (100,100))
                            imgx2=pygame.transform.scale(pygame.image.load("./chessart/WN.png",), (100,100))
                            imgx3=pygame.transform.scale(pygame.image.load("./chessart/WB.png",), (100,100))
                            gamedisplay.blit(imgx,[x*100,(y*100)+200])
                            gamedisplay.blit(imgx1,[(x*100)+100,(y*100)+200])
                            gamedisplay.blit(imgx2,[x*100,(y*100)+100])
                            gamedisplay.blit(imgx3,[(x*100)+100,(y*100)+100])
                            promote=[[y+2,x],[y+2,x+1],[y+1,x],[y+1,x+1],[m,n],[y,x]]










                else:
                    drawchesspieces()
                    coords = pygame.mouse.get_pos()
                    x=math.floor(coords[0]/100)
                    y=math.floor(coords[1]/100)
                    mx=[]
                    if(chessBoard.gameTiles[y][x].pieceonTile.alliance=='White'):
                        moves=chessBoard.gameTiles[y][x].pieceonTile.legalmoveb(chessBoard.gameTiles)
                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='k'):
                            ax=movex.castlingw(chessBoard.gameTiles)
                            if not len(ax)==0:
                                for l in ax:
                                    if l=='ks':
                                        moves.append([7,6])
                                    if l=='qs':
                                        moves.append([7,2])
                        if(chessBoard.gameTiles[y][x].pieceonTile.tostring()=='p'):
                            ay=movex.enpassantb(chessBoard.gameTiles,y,x)
                            if not len(ay)==0:
                                if ay[1]=='r':
                                    moves.append([y-1,x+1])
                                else:
                                    moves.append([y-1,x-1])


                    if chessBoard.gameTiles[y][x].pieceonTile.alliance=='White':
                        lx=movex.pinnedw(chessBoard.gameTiles,moves,y,x)
                    moves=lx

                    if not turn%2==0:
                        moves=[]

                    if chessBoard.gameTiles[y][x].pieceonTile.alliance=='Black':
                        moves=[]

                    if chessBoard.gameTiles[y][x].pieceonTile.tostring()=='-':
                        moves=[]


                    # Draw modern move indicators
                    for move_pos in moves:
                        mx = move_pos[1] * 100
                        my = move_pos[0] * 100
                        # Draw a semi-transparent highlight
                        highlight_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
                        pygame.draw.rect(highlight_surface, (124, 252, 0, 100), (0, 0, 100, 100))
                        pygame.draw.rect(highlight_surface, (50, 205, 50, 200), (0, 0, 100, 100), 3)
                        gamedisplay.blit(highlight_surface, (mx, my))
                        # Draw a dot in the center if it's an empty square
                        if chessBoard.gameTiles[move_pos[0]][move_pos[1]].pieceonTile.tostring() == "-":
                            pygame.draw.circle(gamedisplay, (50, 205, 50), (mx + 50, my + 50), 15)
                        else:
                            # Draw border for capture moves
                            pygame.draw.rect(gamedisplay, (255, 0, 0), (mx, my, 100, 100), 4)









        for img in allpieces:
            gamedisplay.blit(img[0],img[1])




        pygame.display.update()
        clock.tick(60)


def draw_end_screen(message_text, message_rect):
    """Draw a modern end game screen"""
    # Draw semi-transparent overlay
    overlay = pygame.Surface((800, 800), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 200))
    gamedisplay.blit(overlay, (0, 0))
    
    # Draw message box
    box_rect = pygame.Rect(150, 300, 500, 200)
    draw_gradient_rect(gamedisplay, DARK_BG, LIGHT_BG, [box_rect.x, box_rect.y, box_rect.width, box_rect.height])
    pygame.draw.rect(gamedisplay, TEXT_GOLD, [box_rect.x, box_rect.y, box_rect.width, box_rect.height], 4)
    
    # Draw message
    gamedisplay.blit(message_text, message_rect)
    
    # Draw subtitle
    subtitle = small_font.render('Click anywhere to close', True, TEXT_WHITE)
    subtitle_rect = subtitle.get_rect(center=(400, 450))
    gamedisplay.blit(subtitle, subtitle_rect)

if saki=='end1':
    quitgame=False
    while not quitgame:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quitgame= True
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                quitgame = True
                pygame.quit()
                quit()

        drawchesspieces()
        draw_end_screen(text3, textRect3)
        pygame.display.update()
        clock.tick(60)

if saki=='end2':
    quitgame=False
    while not quitgame:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quitgame= True
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                quitgame = True
                pygame.quit()
                quit()

        drawchesspieces()
        draw_end_screen(text4, textRect4)
        pygame.display.update()
        clock.tick(60)

if saki=='end3':
    quitgame=False
    while not quitgame:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quitgame= True
                pygame.quit()
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                quitgame = True
                pygame.quit()
                quit()

        drawchesspieces()
        draw_end_screen(text5, textRect5)
        pygame.display.update()
        clock.tick(60)

