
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


def bt_dang22_p4_b5_c2_hh10(self):
    def fmt_sq(n):
        return '(%d)^2'%n if n<0 else '%d^2'%n
    def fmt_shift(vname,val):
        if val>0:
            return '%s-%d'%(vname,val)
        return '%s+%d'%(vname,-val)
    def fmt_expand(vname,a,b):
        lin=-2*a
        lin_s='+%d%s'%(lin,vname) if lin>0 else '%d%s'%(lin,vname)
        return '%s^2%s+%d+%d'%(vname,lin_s,a**2,b**2)
    lisdang=['1','2','3']
    dang=random.choice(lisdang)
    if dang=='1':
        while True:
            p=random.choice([-4,-3,-2,-1,1,2,3,4])
            q=random.choice([-4,-3,-2,-1,1,2,3,4])
            if abs(p)!=abs(q):
                break
        s=random.choice([-1,1])
        xA,yA=p,q
        xB,yB=p+s*q,q-s*p
        dx,dy=xB-xA,yB-yA
        d1=p**2+q**2
        xD=Rational((xB**2+yB**2)-(xA**2+yA**2),2*(xB-xA))
        OA_sym=sp.sqrt(d1)
        OB_sym=sp.sqrt(2*d1)
        AB_sym=sp.sqrt(d1)
        P_sym=sp.simplify(OA_sym+OB_sym+AB_sym)
        S_val=Rational(d1,2)
        noidungcauhoi=('Cho các điểm $A(%d;%d)$, $B(%d;%d)$.\\\\\n'
                       'a) Tìm tọa độ điểm $D$ nằm trên trục $Ox$ và cách đều hai điểm $A$ và $B$.\\\\\n'
                       'b) Tính chu vi và diện tích tam giác $OAB$.\n'%(xA,yA,xB,yB))
        lg_a=('\\item Vì $D$ nằm trên trục $Ox$ nên $D(x;0)$.\\\\\n'
              'Ta có $DA=DB \\Leftrightarrow DA^2=DB^2 \\Leftrightarrow (%s)^2+%s=(%s)^2+%s$\\\\\n'
              '$\\Leftrightarrow %s=%s \\Leftrightarrow x=%s$ nên $D\\left(%s;0\\right)$.\n'%(fmt_shift('x',xA),fmt_sq(yA),fmt_shift('x',xB),fmt_sq(yB),fmt_expand('x',xA,yA),fmt_expand('x',xB,yB),latex(xD),latex(xD)))
        lg_b=('\\item Chu vi tam giác $OAB$ là:\\\\\n'
              '$OA+OB+AB=\\sqrt{%s+%s}+\\sqrt{%s+%s}+\\sqrt{%s+%s}=%s$.\\\\\n'
              'Ta có $OA=AB=%s$ và $OB=%s=OA\\sqrt{2}$ nên tam giác $OAB$ là tam giác vuông cân tại $A$.\\\\\n'
              'Vậy diện tích tam giác $OAB$ là $S=\\frac{OA\\cdot AB}{2}=%s$.\n'%(fmt_sq(xA),fmt_sq(yA),fmt_sq(xB),fmt_sq(yB),fmt_sq(dx),fmt_sq(dy),latex(P_sym),latex(OA_sym),latex(OB_sym),latex(S_val)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    if dang=='2':
        while True:
            p=random.choice([-4,-3,-2,-1,1,2,3,4])
            q=random.choice([-4,-3,-2,-1,1,2,3,4])
            if abs(p)!=abs(q):
                break
        s=random.choice([-1,1])
        xA,yA=p,q
        xB,yB=p+s*q,q-s*p
        dx,dy=xB-xA,yB-yA
        d1=p**2+q**2
        yD=Rational((xB**2+yB**2)-(xA**2+yA**2),2*(yB-yA))
        OA_sym=sp.sqrt(d1)
        OB_sym=sp.sqrt(2*d1)
        AB_sym=sp.sqrt(d1)
        P_sym=sp.simplify(OA_sym+OB_sym+AB_sym)
        S_val=Rational(d1,2)
        noidungcauhoi=('Cho các điểm $A(%d;%d)$, $B(%d;%d)$.\\\\\n'
                       'a) Tìm tọa độ điểm $D$ nằm trên trục $Oy$ và cách đều hai điểm $A$ và $B$.\\\\\n'
                       'b) Tính chu vi và diện tích tam giác $OAB$.\n'%(xA,yA,xB,yB))
        lg_a=('\\item Vì $D$ nằm trên trục $Oy$ nên $D(0;y)$.\\\\\n'
              'Ta có $DA=DB \\Leftrightarrow DA^2=DB^2 \\Leftrightarrow (%s)^2+%s=(%s)^2+%s$\\\\\n'
              '$\\Leftrightarrow %s=%s \\Leftrightarrow y=%s$ nên $D\\left(0;%s\\right)$.\n'%(fmt_shift('y',yA),fmt_sq(xA),fmt_shift('y',yB),fmt_sq(xB),fmt_expand('y',yA,xA),fmt_expand('y',yB,xB),latex(yD),latex(yD)))
        lg_b=('\\item Chu vi tam giác $OAB$ là:\\\\\n'
              '$OA+OB+AB=\\sqrt{%s+%s}+\\sqrt{%s+%s}+\\sqrt{%s+%s}=%s$.\\\\\n'
              'Ta có $OA=AB=%s$ và $OB=%s=OA\\sqrt{2}$ nên tam giác $OAB$ là tam giác vuông cân tại $A$.\\\\\n'
              'Vậy diện tích tam giác $OAB$ là $S=\\frac{OA\\cdot AB}{2}=%s$.\n'%(fmt_sq(xA),fmt_sq(yA),fmt_sq(xB),fmt_sq(yB),fmt_sq(dx),fmt_sq(dy),latex(P_sym),latex(OA_sym),latex(OB_sym),latex(S_val)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    if dang=='3':
        while True:
            p=random.choice([-3,-2,-1,1,2,3])
            q=random.choice([-3,-2,-1,1,2,3])
            k1=random.choice([1,2])
            k2=random.choice([1,2])
            s=random.choice([-1,1])
            xA,yA=k1*p,k1*q
            xB,yB=-s*k2*q,s*k2*p
            if xA!=xB and yA!=yB:
                break
        dx,dy=xB-xA,yB-yA
        OA2=xA**2+yA**2
        OB2=xB**2+yB**2
        AB2=dx**2+dy**2
        xD=Rational(OB2-OA2,2*(xB-xA))
        OA_sym=sp.sqrt(OA2)
        OB_sym=sp.sqrt(OB2)
        AB_sym=sp.sqrt(AB2)
        P_sym=sp.simplify(OA_sym+OB_sym+AB_sym)
        S_val=Rational(k1*k2*(p**2+q**2),2)
        noidungcauhoi=('Cho các điểm $A(%d;%d)$, $B(%d;%d)$.\\\\\n'
                       'a) Tìm tọa độ điểm $D$ nằm trên trục $Ox$ và cách đều hai điểm $A$ và $B$.\\\\\n'
                       'b) Tính chu vi và diện tích tam giác $OAB$.\n'%(xA,yA,xB,yB))
        lg_a=('\\item Vì $D$ nằm trên trục $Ox$ nên $D(x;0)$.\\\\\n'
              'Ta có $DA=DB \\Leftrightarrow DA^2=DB^2 \\Leftrightarrow (%s)^2+%s=(%s)^2+%s$\\\\\n'
              '$\\Leftrightarrow %s=%s \\Leftrightarrow x=%s$ nên $D\\left(%s;0\\right)$.\n'%(fmt_shift('x',xA),fmt_sq(yA),fmt_shift('x',xB),fmt_sq(yB),fmt_expand('x',xA,yA),fmt_expand('x',xB,yB),latex(xD),latex(xD)))
        lg_b=('\\item Chu vi tam giác $OAB$ là:\\\\\n'
              '$OA+OB+AB=\\sqrt{%s+%s}+\\sqrt{%s+%s}+\\sqrt{%s+%s}=%s$.\\\\\n'
              'Ta có $OA=%s$, $OB=%s$, $AB=%s$. Vì $OA^2+OB^2=%d+%d=%d=AB^2$ nên tam giác $OAB$ vuông tại $O$.\\\\\n'
              'Vậy diện tích tam giác $OAB$ là $S=\\frac{OA\\cdot OB}{2}=%s$.\n'%(fmt_sq(xA),fmt_sq(yA),fmt_sq(xB),fmt_sq(yB),fmt_sq(dx),fmt_sq(dy),latex(P_sym),latex(OA_sym),latex(OB_sym),latex(AB_sym),OA2,OB2,AB2,latex(S_val)))
        loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
