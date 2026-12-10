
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


def bt_dang24_p4_b5_c2_hh10(self):
    def fmt_vec_comb(terms):
        res=''
        for idx,(c,name) in enumerate(terms):
            if idx==0:
                if c==1:
                    res+=name
                elif c==-1:
                    res+='-'+name
                else:
                    res+='%d%s'%(c,name)
            else:
                if c==1:
                    res+='+'+name
                elif c==-1:
                    res+='-'+name
                elif c>0:
                    res+='+%d%s'%(c,name)
                else:
                    res+='%d%s'%(c,name)
        return res
    def fmt_lin_sym(c_val,k_val,v_name):
        if c_val==0:
            if k_val==1:
                return v_name
            if k_val==-1:
                return '-'+v_name
            return '%s%s'%(latex(k_val),v_name)
        s_c=latex(c_val)
        if k_val==1:
            return '%s+%s'%(s_c,v_name)
        if k_val==-1:
            return '%s-%s'%(s_c,v_name)
        if k_val>0:
            return '%s+%s%s'%(s_c,latex(k_val),v_name)
        return '%s%s%s'%(s_c,latex(k_val),v_name)
    def fmt_var_minus(v_name,val):
        if val==0:
            return v_name
        if val>0:
            return '%s-%s'%(v_name,latex(val))
        return '%s+%s'%(v_name,latex(-val))
    def fmt_paren_sq(expr_s):
        if '\\frac' in expr_s:
            return '\\left(%s\\right)^2'%expr_s
        return '(%s)^2'%expr_s
    lisdang=['1','2','3']
    dang=random.choice(lisdang)
    pairs=[(1,2,1,1),(1,3,1,1),(1,1,1,2),(1,1,1,3),(2,1,1,1),(1,2,1,3),(2,1,1,3),(1,2,2,1)]
    while True:
        a1=1
        b1=random.choice([2,3,4])
        c1=random.choice([-5,-4,-3,-2,2,3,4])
        S1=a1+b1+c1
        if S1==0:
            continue
        p1,q1,p2,q2=random.choice(pairs)
        k1=p1+q1
        k2=p2+q2
        g=math.gcd(k1,k2)
        m1=k2//g
        m2=k1//g
        L=m1*k1
        xA,yA=randint(-5,5),randint(-5,5)
        xB,yB=randint(-5,5),randint(-5,5)
        xC,yC=randint(-5,5),randint(-5,5)
        if len({(xA,yA),(xB,yB),(xC,yC)})<3:
            continue
        X0=a1*xA+b1*xB+c1*xC
        Y0=a1*yA+b1*yB+c1*yC
        xH=Rational(p1*xA+q1*xB,k1)
        yH=Rational(p1*yA+q1*yB,k1)
        xK=Rational(p2*xA+q2*xC,k2)
        yK=Rational(p2*yA+q2*yC,k2)
        if dang=='1' and Y0!=0 and xH*xK<0 and yH!=yK:
            break
        if dang=='2' and X0!=0 and yH*yK<0 and xH!=xK:
            break
        if dang=='3' and Y0!=0 and xH*xK>0 and yH!=yK:
            break
    vecM_s=fmt_vec_comb([(a1,'\\overrightarrow{MA}'),(b1,'\\overrightarrow{MB}'),(c1,'\\overrightarrow{MC}')])
    vec1_s=fmt_vec_comb([(p1,'\\overrightarrow{NA}'),(q1,'\\overrightarrow{NB}')])
    vec2_s=fmt_vec_comb([(p2,'\\overrightarrow{NA}'),(q2,'\\overrightarrow{NC}')])
    c1_s='' if m1==1 else '%d'%m1
    c2_s='' if m2==1 else '%d'%m2
    Q_s='%s|%s|+%s|%s|'%(c1_s,vec1_s,c2_s,vec2_s)
    u1x,u1y=p1*xA+q1*xB,p1*yA+q1*yB
    u2x,u2y=p2*xA+q2*xC,p2*yA+q2*yC
    v1x_s=fmt_lin_sym(u1x,-k1,'x_N')
    v1y_s=fmt_lin_sym(u1y,-k1,'y_N')
    v2x_s=fmt_lin_sym(u2x,-k2,'x_N')
    v2y_s=fmt_lin_sym(u2y,-k2,'y_N')
    sq_raw='%s\\sqrt{%s+%s}+%s\\sqrt{%s+%s}'%(c1_s,fmt_paren_sq(v1x_s),fmt_paren_sq(v1y_s),c2_s,fmt_paren_sq(v2x_s),fmt_paren_sq(v2y_s))
    sq_fac='%d\\left[\\sqrt{%s+%s}+\\sqrt{%s+%s}\\right]'%(L,fmt_paren_sq(fmt_lin_sym(xH,-1,'x_N')),fmt_paren_sq(fmt_lin_sym(yH,-1,'y_N')),fmt_paren_sq(fmt_lin_sym(xK,-1,'x_N')),fmt_paren_sq(fmt_lin_sym(yK,-1,'y_N')))
    ptH_s='H\\left(%s;%s\\right)'%(latex(xH),latex(yH))
    ptK_s='K\\left(%s;%s\\right)'%(latex(xK),latex(yK))
    b_intro=('\\item Gọi $N(x_N;y_N)$.\\\\\n'
             'Ta có $\\overrightarrow{NA}=(%s;%s)$; $\\overrightarrow{NB}=(%s;%s)$; $\\overrightarrow{NC}=(%s;%s)$.\\\\\n'
             '$\\Rightarrow %s=(%s;%s)$; $%s=(%s;%s)$.\\\\\n'
             'Biểu thức $Q=%s$\\\\\n'
             '$=%s$\\\\\n'
             '$=%s$\\\\\n'%(fmt_lin_sym(xA,-1,'x_N'),fmt_lin_sym(yA,-1,'y_N'),fmt_lin_sym(xB,-1,'x_N'),fmt_lin_sym(yB,-1,'y_N'),fmt_lin_sym(xC,-1,'x_N'),fmt_lin_sym(yC,-1,'y_N'),vec1_s,v1x_s,v1y_s,vec2_s,v2x_s,v2y_s,Q_s,sq_raw,sq_fac))
    if dang=='1':
        xM_expr=fmt_lin_sym(X0,-S1,'x_M')
        xM_val=Rational(X0,S1)
        absY0=abs(Y0)
        KHx=xH-xK
        KHy=yH-yK
        KNx=-xK
        KNy_s=fmt_var_minus('y',yK)
        yN=sp.simplify((xH*yK-xK*yH)/(xH-xK))
        noidungcauhoi=('Cho $3$ điểm $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                       'a) Xác định tọa độ điểm $M$ trên trục hoành sao cho $P=|%s|$ nhỏ nhất.\\\\\n'
                       'b) Xác định tọa độ điểm $N$ trên trục tung sao cho $Q=%s$ nhỏ nhất.\n'%(xA,yA,xB,yB,xC,yC,vecM_s,Q_s))
        lg_a=('\\item Gọi $M\\in Ox \\Rightarrow M(x_M;0)$. Ta có $\\begin{cases} \\overrightarrow{MA}=(%s;%d) \\\\ \\overrightarrow{MB}=(%s;%d) \\\\ \\overrightarrow{MC}=(%s;%d) \\end{cases} \\Rightarrow %s=(%s;%d)$.\\\\\n'
              'Biểu thức $P=|%s|=\\sqrt{%s+%d^2}\\ge %d$.\\\\\n'
              'Dấu "$=$" xảy ra $\\Leftrightarrow %s=0 \\Leftrightarrow x_M=%s \\Rightarrow M\\left(%s;0\\right)$.\n'%(fmt_lin_sym(xA,-1,'x_M'),yA,fmt_lin_sym(xB,-1,'x_M'),yB,fmt_lin_sym(xC,-1,'x_M'),yC,vecM_s,xM_expr,Y0,vecM_s,fmt_paren_sq(xM_expr),absY0,absY0,xM_expr,latex(xM_val),latex(xM_val)))
        lg_b=b_intro+('$=%d(HN+KN)\\ge %dHK$, với $%s$, $%s$.\\\\\n'
                      'Nhận xét: $H, K$ nằm về hai phía so với trục $Oy$ nên dấu "$=$" xảy ra $\\Leftrightarrow N$ nằm giữa $H, K$.\\\\\n'
                      'Gọi $N(0;y)$, ta có $\\overrightarrow{KH}=\\left(%s;%s\\right)$; $\\overrightarrow{KN}=\\left(%s;%s\\right)$ cùng phương nên $\\frac{%s}{%s}=\\frac{%s}{%s} \\Rightarrow y=%s \\Rightarrow N\\left(0;%s\\right)$.\n'%(L,L,ptH_s,ptK_s,latex(KHx),latex(KHy),latex(KNx),KNy_s,latex(KHy),latex(KHx),KNy_s,latex(KNx),latex(yN),latex(yN)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    if dang=='2':
        yM_expr=fmt_lin_sym(Y0,-S1,'y_M')
        yM_val=Rational(Y0,S1)
        absX0=abs(X0)
        KHx=xH-xK
        KHy=yH-yK
        KNx_s=fmt_var_minus('x',xK)
        KNy=-yK
        xN=sp.simplify((xK*yH-xH*yK)/(yH-yK))
        noidungcauhoi=('Cho $3$ điểm $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                       'a) Xác định tọa độ điểm $M$ trên trục tung sao cho $P=|%s|$ nhỏ nhất.\\\\\n'
                       'b) Xác định tọa độ điểm $N$ trên trục hoành sao cho $Q=%s$ nhỏ nhất.\n'%(xA,yA,xB,yB,xC,yC,vecM_s,Q_s))
        lg_a=('\\item Gọi $M\\in Oy \\Rightarrow M(0;y_M)$. Ta có $\\begin{cases} \\overrightarrow{MA}=(%d;%s) \\\\ \\overrightarrow{MB}=(%d;%s) \\\\ \\overrightarrow{MC}=(%d;%s) \\end{cases} \\Rightarrow %s=(%d;%s)$.\\\\\n'
              'Biểu thức $P=|%s|=\\sqrt{%d^2+%s}\\ge %d$.\\\\\n'
              'Dấu "$=$" xảy ra $\\Leftrightarrow %s=0 \\Leftrightarrow y_M=%s \\Rightarrow M\\left(0;%s\\right)$.\n'%(xA,fmt_lin_sym(yA,-1,'y_M'),xB,fmt_lin_sym(yB,-1,'y_M'),xC,fmt_lin_sym(yC,-1,'y_M'),vecM_s,X0,yM_expr,vecM_s,absX0,fmt_paren_sq(yM_expr),absX0,yM_expr,latex(yM_val),latex(yM_val)))
        lg_b=b_intro+('$=%d(HN+KN)\\ge %dHK$, với $%s$, $%s$.\\\\\n'
                      'Nhận xét: $H, K$ nằm về hai phía so với trục $Ox$ nên dấu "$=$" xảy ra $\\Leftrightarrow N$ nằm giữa $H, K$.\\\\\n'
                      'Gọi $N(x;0)$, ta có $\\overrightarrow{KH}=\\left(%s;%s\\right)$; $\\overrightarrow{KN}=\\left(%s;%s\\right)$ cùng phương nên $\\frac{%s}{%s}=\\frac{%s}{%s} \\Rightarrow x=%s \\Rightarrow N\\left(%s;0\\right)$.\n'%(L,L,ptH_s,ptK_s,latex(KHx),latex(KHy),KNx_s,latex(KNy),latex(KHx),latex(KHy),KNx_s,latex(KNy),latex(xN),latex(xN)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    if dang=='3':
        xM_expr=fmt_lin_sym(X0,-S1,'x_M')
        xM_val=Rational(X0,S1)
        absY0=abs(Y0)
        xKp=-xK
        yKp=yK
        ptKp_s='K\'\\left(%s;%s\\right)'%(latex(xKp),latex(yKp))
        KpHx=xH-xKp
        KpHy=yH-yKp
        KpNx=-xKp
        KpNy_s=fmt_var_minus('y',yKp)
        yN=sp.simplify((xH*yKp-xKp*yH)/(xH-xKp))
        noidungcauhoi=('Cho $3$ điểm $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                       'a) Xác định tọa độ điểm $M$ trên trục hoành sao cho $P=|%s|$ nhỏ nhất.\\\\\n'
                       'b) Xác định tọa độ điểm $N$ trên trục tung sao cho $Q=%s$ nhỏ nhất.\n'%(xA,yA,xB,yB,xC,yC,vecM_s,Q_s))
        lg_a=('\\item Gọi $M\\in Ox \\Rightarrow M(x_M;0)$. Ta có $\\begin{cases} \\overrightarrow{MA}=(%s;%d) \\\\ \\overrightarrow{MB}=(%s;%d) \\\\ \\overrightarrow{MC}=(%s;%d) \\end{cases} \\Rightarrow %s=(%s;%d)$.\\\\\n'
              'Biểu thức $P=|%s|=\\sqrt{%s+%d^2}\\ge %d$.\\\\\n'
              'Dấu "$=$" xảy ra $\\Leftrightarrow %s=0 \\Leftrightarrow x_M=%s \\Rightarrow M\\left(%s;0\\right)$.\n'%(fmt_lin_sym(xA,-1,'x_M'),yA,fmt_lin_sym(xB,-1,'x_M'),yB,fmt_lin_sym(xC,-1,'x_M'),yC,vecM_s,xM_expr,Y0,vecM_s,fmt_paren_sq(xM_expr),absY0,absY0,xM_expr,latex(xM_val),latex(xM_val)))
        lg_b=b_intro+('$=%d(HN+KN)$, với $%s$, $%s$.\\\\\n'
                      'Nhận xét: $H, K$ nằm về cùng một phía so với trục $Oy$. Gọi $%s$ là điểm đối xứng với $K$ qua trục $Oy$.\\\\\n'
                      'Vì $N\\in Oy$ nên $KN=K\'N$, suy ra $Q=%d(HN+K\'N)\\ge %dHK\'$. Do $H, K\'$ nằm về hai phía so với trục $Oy$ nên dấu "$=$" xảy ra $\\Leftrightarrow N$ nằm giữa $H, K\'$.\\\\\n'
                      'Gọi $N(0;y)$, ta có $\\overrightarrow{K\'H}=\\left(%s;%s\\right)$; $\\overrightarrow{K\'N}=\\left(%s;%s\\right)$ cùng phương nên $\\frac{%s}{%s}=\\frac{%s}{%s} \\Rightarrow y=%s \\Rightarrow N\\left(0;%s\\right)$.\n'%(L,ptH_s,ptK_s,ptKp_s,L,L,latex(KpHx),latex(KpHy),latex(KpNx),KpNy_s,latex(KpHy),latex(KpHx),KpNy_s,latex(KpNx),latex(yN),latex(yN)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
