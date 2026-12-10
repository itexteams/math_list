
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


def bt_dang20_p4_b5_c2_hh10(self):
    def fmt_num(n):
        return '(%d)'%n if n<0 else '%d'%n
    def fmt_dot(a1,a2,b1,b2):
        return '%s\\cdot %s+%s\\cdot %s'%(fmt_num(a1),fmt_num(a2),fmt_num(b1),fmt_num(b2))
    def fmt_sq(n):
        return '(%d)^2'%n if n<0 else '%d^2'%n
    def fmt_shift(vname,val):
        if val==0:
            return vname
        if val>0:
            return '%s-%d'%(vname,val)
        return '%s+%d'%(vname,-val)
    def fmt_fac(coeff,vname,val,is_first):
        inner=fmt_shift(vname,val)
        wrapped=inner if val==0 else '(%s)'%inner
        if is_first:
            if coeff==1:
                return inner
            if coeff==-1:
                return '-'+wrapped
            return '%d%s'%(coeff,wrapped)
        if coeff==1:
            return '+'+inner
        if coeff==-1:
            return '-'+wrapped
        if coeff>0:
            return '+%d%s'%(coeff,wrapped)
        return '%d%s'%(coeff,wrapped)
    def fmt_line(a_c,b_c,c_c):
        g=math.gcd(math.gcd(abs(a_c),abs(b_c)),abs(c_c))
        if g>1:
            a_c,b_c,c_c=a_c//g,b_c//g,c_c//g
        if a_c<0 or (a_c==0 and b_c<0):
            a_c,b_c,c_c=-a_c,-b_c,-c_c
        parts=[]
        if a_c!=0:
            parts.append('x' if a_c==1 else ('-x' if a_c==-1 else '%dx'%a_c))
        if b_c!=0:
            if not parts:
                parts.append('y' if b_c==1 else ('-y' if b_c==-1 else '%dy'%b_c))
            else:
                if b_c==1:
                    parts.append('+y')
                elif b_c==-1:
                    parts.append('-y')
                elif b_c>0:
                    parts.append('+%dy'%b_c)
                else:
                    parts.append('%dy'%b_c)
        if c_c!=0:
            parts.append('+%d'%c_c if c_c>0 else '%d'%c_c)
        return ''.join(parts)+'=0'
    def fmt_ang(cos_val,k1,k2):
        if k1==k2:
            return '=45^\\circ'
        ang_deg=math.degrees(math.acos(float(cos_val)))
        deg_int=int(ang_deg)
        min_int=int(round((ang_deg-deg_int)*60))
        if min_int==60:
            deg_int+=1
            min_int=0
        if min_int==0:
            return '\\approx %d^\\circ'%deg_int
        return '\\approx %d^\\circ %d\''%(deg_int,min_int)
    lisdang=['1','2']
    dang=random.choice(lisdang)
    if dang=='1':
        while True:
            xA=randint(-5,5)
            yA=randint(-5,5)
            p=random.choice([-4,-3,-2,-1,1,2,3,4])
            q=random.choice([-4,-3,-2,-1,1,2,3,4])
            k1=random.choice([1,2])
            k2=random.choice([1,2,3])
            s=random.choice([-1,1])
            xAB=k1*p
            yAB=k1*q
            xAC=-s*k2*q
            yAC=s*k2*p
            xB=xA+xAB
            yB=yA+yAB
            xC=xA+xAC
            yC=yA+yAC
            xBC=xC-xB
            yBC=yC-yB
            if xBC!=0 and yBC!=0:
                break
        xBA=-xAB
        yBA=-yAB
        cosB=sp.simplify(Rational(xBC*xBA+yBC*yBA,1)/(sp.sqrt(xBC**2+yBC**2)*sp.sqrt(xBA**2+yBA**2)))
        ang_str=fmt_ang(cosB,k1,k2)
        a1,b1,c1=xBC,yBC,-xBC*xA-yBC*yA
        a2,b2,c2=yBC,-xBC,-yBC*xB+xBC*yB
        eq1=fmt_line(a1,b1,c1)
        eq2=fmt_line(a2,b2,c2)
        xH=Rational(c2*b1-c1*b2,a1*b2-a2*b1)
        yH=Rational(a2*c1-a1*c2,a1*b2-a2*b1)
        sh_xA=fmt_shift('x',xA)
        sh_yA=fmt_shift('y',yA)
        sh_xB=fmt_shift('x',xB)
        sh_yB=fmt_shift('y',yB)
        noidungcauhoi=('Cho tam giác $ABC$ có $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                       'a) Chứng minh tam giác $ABC$ vuông tại $A$.\\\\\n'
                       'b) Tính góc $B$ của tam giác $ABC$.\\\\\n'
                       'c) Xác định hình chiếu của $A$ lên cạnh $BC$.\n'%(xA,yA,xB,yB,xC,yC))
        lg_a=('\\item Ta có $\\overrightarrow{AB}(%d;%d)$, $\\overrightarrow{AC}(%d;%d) \\Rightarrow \\overrightarrow{AB}\\cdot\\overrightarrow{AC}=%s=0$.\\\\\n'
              'Do đó $\\overrightarrow{AB}\\perp\\overrightarrow{AC}$ hay tam giác $ABC$ vuông tại $A$.\n'%(xAB,yAB,xAC,yAC,fmt_dot(xAB,xAC,yAB,yAC)))
        lg_b=('\\item Ta có $\\overrightarrow{BC}(%d;%d)$, $\\overrightarrow{BA}(%d;%d)$.\\\\\n'
              'Suy ra $\\cos B=\\cos(\\overrightarrow{BC},\\overrightarrow{BA})=\\frac{%s}{\\sqrt{%s+%s}\\sqrt{%s+%s}}=%s \\Rightarrow \\widehat{B}%s$.\n'%(xBC,yBC,xBA,yBA,fmt_dot(xBC,xBA,yBC,yBA),fmt_sq(xBC),fmt_sq(yBC),fmt_sq(xBA),fmt_sq(yBA),latex(cosB),ang_str))
        lg_c=('\\item Gọi $H(x;y)$ là hình chiếu của $A$ lên $BC$.\\\\\n'
              'Ta có: $\\overrightarrow{AH}(%s;%s)$, $\\overrightarrow{BH}(%s;%s)$, $\\overrightarrow{BC}(%d;%d)$.\\\\\n'
              '$AH\\perp BC \\Leftrightarrow \\overrightarrow{AH}\\cdot\\overrightarrow{BC}=0 \\Leftrightarrow %s%s=0$ hay $%s$ $(1)$.\\\\\n'
              'Mặt khác $\\overrightarrow{BH},\\overrightarrow{BC}$ cùng phương nên $\\frac{%s}{%d}=\\frac{%s}{%d} \\Leftrightarrow %s$ $(2)$.\\\\\n'
              'Từ $(1)$ và $(2)$ suy ra $x=%s$, $y=%s$.\\\\\n'
              'Vậy hình chiếu của $A$ lên $BC$ là $H\\left(%s;%s\\right)$.\n'%(sh_xA,sh_yA,sh_xB,sh_yB,xBC,yBC,fmt_fac(xBC,'x',xA,True),fmt_fac(yBC,'y',yA,False),eq1,sh_xB,xBC,sh_yB,yBC,eq2,latex(xH),latex(yH),latex(xH),latex(yH)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+lg_c+'\\end{enumEX}\n'
    if dang=='2':
        while True:
            xB=randint(-5,5)
            yB=randint(-5,5)
            p=random.choice([-4,-3,-2,-1,1,2,3,4])
            q=random.choice([-4,-3,-2,-1,1,2,3,4])
            k1=random.choice([1,2])
            k2=random.choice([1,2,3])
            s=random.choice([-1,1])
            xBA=k1*p
            yBA=k1*q
            xBC=-s*k2*q
            yBC=s*k2*p
            xA=xB+xBA
            yA=yB+yBA
            xC=xB+xBC
            yC=yB+yBC
            xAC=xC-xA
            yAC=yC-yA
            if xAC!=0 and yAC!=0:
                break
        xCA=-xAC
        yCA=-yAC
        xCB=-xBC
        yCB=-yBC
        cosC=sp.simplify(Rational(xCA*xCB+yCA*yCB,1)/(sp.sqrt(xCA**2+yCA**2)*sp.sqrt(xCB**2+yCB**2)))
        ang_str=fmt_ang(cosC,k1,k2)
        a1,b1,c1=xAC,yAC,-xAC*xB-yAC*yB
        a2,b2,c2=yAC,-xAC,-yAC*xA+xAC*yA
        eq1=fmt_line(a1,b1,c1)
        eq2=fmt_line(a2,b2,c2)
        xH=Rational(c2*b1-c1*b2,a1*b2-a2*b1)
        yH=Rational(a2*c1-a1*c2,a1*b2-a2*b1)
        sh_xA=fmt_shift('x',xA)
        sh_yA=fmt_shift('y',yA)
        sh_xB=fmt_shift('x',xB)
        sh_yB=fmt_shift('y',yB)
        noidungcauhoi=('Cho tam giác $ABC$ có $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                       'a) Chứng minh tam giác $ABC$ vuông tại $B$.\\\\\n'
                       'b) Tính góc $C$ của tam giác $ABC$.\\\\\n'
                       'c) Xác định hình chiếu của $B$ lên cạnh $AC$.\n'%(xA,yA,xB,yB,xC,yC))
        lg_a=('\\item Ta có $\\overrightarrow{BA}(%d;%d)$, $\\overrightarrow{BC}(%d;%d) \\Rightarrow \\overrightarrow{BA}\\cdot\\overrightarrow{BC}=%s=0$.\\\\\n'
              'Do đó $\\overrightarrow{BA}\\perp\\overrightarrow{BC}$ hay tam giác $ABC$ vuông tại $B$.\n'%(xBA,yBA,xBC,yBC,fmt_dot(xBA,xBC,yBA,yBC)))
        lg_b=('\\item Ta có $\\overrightarrow{CA}(%d;%d)$, $\\overrightarrow{CB}(%d;%d)$.\\\\\n'
              'Suy ra $\\cos C=\\cos(\\overrightarrow{CA},\\overrightarrow{CB})=\\frac{%s}{\\sqrt{%s+%s}\\sqrt{%s+%s}}=%s \\Rightarrow \\widehat{C}%s$.\n'%(xCA,yCA,xCB,yCB,fmt_dot(xCA,xCB,yCA,yCB),fmt_sq(xCA),fmt_sq(yCA),fmt_sq(xCB),fmt_sq(yCB),latex(cosC),ang_str))
        lg_c=('\\item Gọi $H(x;y)$ là hình chiếu của $B$ lên $AC$.\\\\\n'
              'Ta có: $\\overrightarrow{BH}(%s;%s)$, $\\overrightarrow{AH}(%s;%s)$, $\\overrightarrow{AC}(%d;%d)$.\\\\\n'
              '$BH\\perp AC \\Leftrightarrow \\overrightarrow{BH}\\cdot\\overrightarrow{AC}=0 \\Leftrightarrow %s%s=0$ hay $%s$ $(1)$.\\\\\n'
              'Mặt khác $\\overrightarrow{AH},\\overrightarrow{AC}$ cùng phương nên $\\frac{%s}{%d}=\\frac{%s}{%d} \\Leftrightarrow %s$ $(2)$.\\\\\n'
              'Từ $(1)$ và $(2)$ suy ra $x=%s$, $y=%s$.\\\\\n'
              'Vậy hình chiếu của $B$ lên $AC$ là $H\\left(%s;%s\\right)$.\n'%(sh_xB,sh_yB,sh_xA,sh_yA,xAC,yAC,fmt_fac(xAC,'x',xB,True),fmt_fac(yAC,'y',yB,False),eq1,sh_xA,xAC,sh_yA,yAC,eq2,latex(xH),latex(yH),latex(xH),latex(yH)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+lg_c+'\\end{enumEX}\n'
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
