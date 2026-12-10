
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang25_p4_b5_c2_hh10(self):
    def fmt_term_dot(u,c,v,is_first):
        inner='%d-%s'%(c,v)
        if is_first:
            return '%d(%s)'%(u,inner)
        if u>0:
            return '+%d(%s)'%(u,inner)
        return '%d(%s)'%(u,inner)
    def fmt_sq_lin(c,sg,v):
        if c==0:
            return '%s^2'%v
        if sg==1:
            return '(%d+%s)^2'%(c,v)
        return '(%d-%s)^2'%(c,v)
    def fmt_lin_xy(s,c0):
        res='x+y' if s==1 else 'x-y'
        if c0>0:
            res+='-%d'%c0
        elif c0<0:
            res+='+%d'%(-c0)
        return res
    def fmt_x_of_y(s,d):
        res='y' if s==1 else '-y'
        if d>0:
            res+='+%d'%d
        elif d<0:
            res+='%d'%d
        return res
    def fmt_rhs_y(c_rhs):
        if c_rhs>0:
            return '2y+%d'%c_rhs
        if c_rhs<0:
            return '2y%d'%c_rhs
        return '2y'
    def fmt_quad(b_q,c_q):
        res='y^2'
        if b_q==1:
            res+='+y'
        elif b_q==-1:
            res+='-y'
        elif b_q>0:
            res+='+%dy'%b_q
        elif b_q<0:
            res+='%dy'%b_q
        if c_q>0:
            res+='+%d'%c_q
        elif c_q<0:
            res+='%d'%c_q
        return res+'=0'
    lisdang=['1','2','3']
    dang=random.choice(lisdang)
    target_ang=135 if dang=='2' else 45
    while True:
        xA=random.choice([-5,-4,-3,-2,-1,1,2,3,4,5])
        yA=random.choice([-5,-4,-3,-2,-1,1,2,3,4,5])
        xB=random.choice([-5,-4,-3,-2,-1,1,2,3,4,5])
        yB=random.choice([-5,-4,-3,-2,-1,1,2,3,4,5])
        s=random.choice([-1,1])
        k=random.choice([-4,-3,-2,2,3,4])
        ux=k
        uy=s*k
        xC=xB+ux
        yC=yB+uy
        d=xB-s*yB
        p=xA-d
        r1=s*p
        r2=yA
        if r1==r2 or r1==yB or r2==yB:
            continue
        if abs(r1)>8 or abs(s*r1+d)>8 or abs(s*r2+d)>8:
            continue
        pos_check=(yB-r1)*(yB-r2)
        if dang in ['1','2'] and pos_check>0:
            break
        if dang=='3' and pos_check<0:
            break
    ys=sorted([r1,r2])
    y1,y2=ys[0],ys[1]
    x1,x2=s*y1+d,s*y2+d
    k2=k**2
    c0=xA+s*yA
    c_rhs=-(yA+s*p)
    b_q=-(y1+y2)
    c_q=y1*y2
    ma1x,ma1y=xA-x1,yA-y1
    mb1x,mb1y=xB-x1,yB-y1
    dot1=ma1x*mb1x+ma1y*mb1y
    ang1=45 if dot1>0 else 135
    cos1_s='\\frac{1}{\\sqrt{2}}' if dot1>0 else '-\\frac{1}{\\sqrt{2}}'
    stt1='thỏa mãn' if ang1==target_ang else 'không thỏa mãn'
    ma2x,ma2y=xA-x2,yA-y2
    mb2x,mb2y=xB-x2,yB-y2
    dot2=ma2x*mb2x+ma2y*mb2y
    ang2=45 if dot2>0 else 135
    cos2_s='\\frac{1}{\\sqrt{2}}' if dot2>0 else '-\\frac{1}{\\sqrt{2}}'
    stt2='thỏa mãn' if ang2==target_ang else 'không thỏa mãn'
    pts_ok=[]
    if ang1==target_ang:
        pts_ok.append((x1,y1))
    if ang2==target_ang:
        pts_ok.append((x2,y2))
    if len(pts_ok)==1:
        kl_str='Vậy $M(%d;%d)$ là điểm cần tìm.'%(pts_ok[0][0],pts_ok[0][1])
    else:
        kl_str='Vậy $M(%d;%d)$ hoặc $M(%d;%d)$ là các điểm cần tìm.'%(pts_ok[0][0],pts_ok[0][1],pts_ok[1][0],pts_ok[1][1])
    cos_target_str='|\\cos 135^\\circ|' if target_ang==135 else '\\cos 45^\\circ'
    noidungcauhoi=('Cho ba điểm $A(%d;%d)$, $B(%d;%d)$ và $C(%d;%d)$. Tìm điểm $M$ nằm trên đường thẳng $BC$ sao cho góc $\\widehat{AMB}=%d^\\circ$.\n'%(xA,yA,xB,yB,xC,yC,target_ang))
    loigiai=('Giả sử $M(x;y)$ suy ra $\\overrightarrow{MA}(%d-x;%d-y)$, $\\overrightarrow{MB}(%d-x;%d-y)$, $\\overrightarrow{BC}(%d;%d)$.\\\\\n'
             'Vì $\\widehat{AMB}=%d^\\circ$ suy ra $|\\cos AMB|=|\\cos(\\overrightarrow{MA};\\overrightarrow{BC})|$\\\\\n'
             '$\\Leftrightarrow %s=\\frac{|\\overrightarrow{MA}\\cdot\\overrightarrow{BC}|}{|\\overrightarrow{MA}|\\cdot|\\overrightarrow{BC}|} \\Leftrightarrow \\frac{\\sqrt{2}}{2}=\\frac{|%s%s|}{\\sqrt{%s+%s}\\sqrt{%d+%d}}$\\\\\n'
             '$\\Leftrightarrow \\sqrt{%s+%s}=|%s|$ $(*)$.\\\\\n'
             'Mặt khác $M$ thuộc đường thẳng $BC$ nên hai vectơ $\\overrightarrow{MB},\\overrightarrow{BC}$ cùng phương.\\\\\n'
             'Suy ra $\\frac{%d-x}{%d}=\\frac{%d-y}{%d} \\Leftrightarrow x=%s$ thế vào $(*)$ ta được\\\\\n'
             '$\\sqrt{%s+%s}=|%s| \\Leftrightarrow %s \\Leftrightarrow y=%d$ hoặc $y=%d$.\\\\\n'
             'Với $y=%d \\Rightarrow x=%d$ ta có $\\overrightarrow{MA}(%d;%d)$, $\\overrightarrow{MB}(%d;%d) \\Rightarrow \\cos AMB=\\cos(\\overrightarrow{MA};\\overrightarrow{MB})=%s$.\\\\\n'
             'Khi đó $\\widehat{AMB}=%d^\\circ$ (%s).\\\\\n'
             'Với $y=%d \\Rightarrow x=%d$ ta có $\\overrightarrow{MA}(%d;%d)$, $\\overrightarrow{MB}(%d;%d) \\Rightarrow \\cos AMB=\\cos(\\overrightarrow{MA};\\overrightarrow{MB})=%s$.\\\\\n'
             'Khi đó $\\widehat{AMB}=%d^\\circ$ (%s). %s\n'%(xA,yA,xB,yB,ux,uy,target_ang,cos_target_str,fmt_term_dot(ux,xA,'x',True),fmt_term_dot(uy,yA,'y',False),fmt_sq_lin(xA,-1,'x'),fmt_sq_lin(yA,-1,'y'),k2,k2,fmt_sq_lin(xA,-1,'x'),fmt_sq_lin(yA,-1,'y'),fmt_lin_xy(s,c0),xB,ux,yB,uy,fmt_x_of_y(s,d),fmt_sq_lin(p,-s,'y'),fmt_sq_lin(yA,-1,'y'),fmt_rhs_y(c_rhs),fmt_quad(b_q,c_q),y1,y2,y1,x1,ma1x,ma1y,mb1x,mb1y,cos1_s,ang1,stt1,y2,x2,ma2x,ma2y,mb2x,mb2y,cos2_s,ang2,stt2,kl_str))
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
