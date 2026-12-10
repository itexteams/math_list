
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


def bt_dang18_p4_b5_c2_hh10(self):
    def chuan_dau(s):
        return s.replace('- -', '+').replace('+ -', '-').replace('--', '+').replace('+-', '-')
    lisdang=['1','2']
    dang=random.choice(lisdang)
    if dang=='1':
        cases=[('A','B','C','a','b','c'),('B','C','A','b','c','a'),('C','A','B','c','a','b')]
        X,Y,Z,xs,ys,zs=random.choice(cases)
        d={'X':X,'Y':Y,'Z':Z,'x':xs,'y':ys,'z':zs}
        hinhve=(
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line join=round, line cap=round, line width=1pt]\n'
            '\\coordinate (%(Y)s) at (0,0);\n'
            '\\coordinate (%(Z)s) at (5.2,0);\n'
            '\\coordinate (%(X)s) at (1.3,3.0);\n'
            '\\coordinate (D) at (2.08,0);\n'
            '\\coordinate (M) at (2.6,0);\n'
            '\\draw (%(X)s)--(%(Y)s)--(%(Z)s)--cycle (%(X)s)--(D) (%(X)s)--(M);\n'
            '\\foreach \\p/\\pos in {%(X)s/above,%(Y)s/left,%(Z)s/right,D/below,M/below}{\\fill (\\p) circle (1.5pt) node[\\pos] {$\\p$};}\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
            %d
        )
        noidungcauhoi=(
            'Cho tam giác $ABC$ có $BC = a$, $CA = b$, $AB = c$. $M$ là trung điểm của $%(Y)s%(Z)s$, $D$ là chân đường phân giác trong góc $%(X)s$. \\\\ \n'
            'a) Tính $\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s}$ từ đó suy ra $\\cos %(X)s$. \\\\ \n'
            'b) Tính $\\overrightarrow{%(X)sM}^2$ và $\\overrightarrow{%(X)sD}^2$. \n'
            %d
        )
        loigiai_text=(
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Ta có $\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s} = \\dfrac{1}{2}\\left[\\overrightarrow{%(X)s%(Y)s}^2 + \\overrightarrow{%(X)s%(Z)s}^2 - \\left(\\overrightarrow{%(X)s%(Y)s} - \\overrightarrow{%(X)s%(Z)s}\\right)^2\\right] = \\dfrac{1}{2}\\left[%(X)s%(Y)s^2 + %(X)s%(Z)s^2 - %(Z)s%(Y)s^2\\right] = \\dfrac{1}{2}\\left(%(z)s^2 + %(y)s^2 - %(x)s^2\\right)$.\\\\ \n'
            'Mặt khác $\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s} = %(X)s%(Y)s\\cdot %(X)s%(Z)s\\cos %(X)s = %(z)s%(y)s\\cos %(X)s$.\\\\ \n'
            'Suy ra $\\dfrac{1}{2}\\left(%(z)s^2 + %(y)s^2 - %(x)s^2\\right) = %(z)s%(y)s\\cos %(X)s$ hay $\\cos %(X)s = \\dfrac{%(z)s^2 + %(y)s^2 - %(x)s^2}{2%(y)s%(z)s}$.\n'
            '\\item Vì $M$ là trung điểm của $%(Y)s%(Z)s$ nên $\\overrightarrow{%(X)sM} = \\dfrac{1}{2}\\left(\\overrightarrow{%(X)s%(Y)s} + \\overrightarrow{%(X)s%(Z)s}\\right)$.\\\\ \n'
            'Suy ra $\\overrightarrow{%(X)sM}^2 = \\dfrac{1}{4}\\left(\\overrightarrow{%(X)s%(Y)s} + \\overrightarrow{%(X)s%(Z)s}\\right)^2 = \\dfrac{1}{4}\\left(\\overrightarrow{%(X)s%(Y)s}^2 + 2\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s} + \\overrightarrow{%(X)s%(Z)s}^2\\right)$.\\\\ \n'
            'Theo câu a) ta có $\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s} = \\dfrac{1}{2}\\left(%(z)s^2 + %(y)s^2 - %(x)s^2\\right)$.\\\\ \n'
            'Khi đó $\\overrightarrow{%(X)sM}^2 = \\dfrac{1}{4}\\left(%(z)s^2 + 2\\cdot\\dfrac{1}{2}\\left(%(z)s^2 + %(y)s^2 - %(x)s^2\\right) + %(y)s^2\\right) = \\dfrac{2\\left(%(y)s^2 + %(z)s^2\\right) - %(x)s^2}{4}$.\\\\ \n'
            'Theo tính chất đường phân giác thì $\\dfrac{%(Y)sD}{D%(Z)s} = \\dfrac{%(X)s%(Y)s}{%(X)s%(Z)s} = \\dfrac{%(z)s}{%(y)s} \\Rightarrow \\overrightarrow{%(Y)sD} = \\dfrac{%(Y)sD}{D%(Z)s}\\overrightarrow{D%(Z)s} = \\dfrac{%(z)s}{%(y)s}\\overrightarrow{D%(Z)s}$ $(*)$.\\\\ \n'
            'Mặt khác $\\overrightarrow{%(Y)sD} = \\overrightarrow{%(X)sD} - \\overrightarrow{%(X)s%(Y)s}$ và $\\overrightarrow{D%(Z)s} = \\overrightarrow{%(X)s%(Z)s} - \\overrightarrow{%(X)sD}$ thay vào $(*)$ ta được\\\\ \n'
            '$\\overrightarrow{%(X)sD} - \\overrightarrow{%(X)s%(Y)s} = \\dfrac{%(z)s}{%(y)s}\\left(\\overrightarrow{%(X)s%(Z)s} - \\overrightarrow{%(X)sD}\\right) \\Leftrightarrow (%(y)s + %(z)s)\\overrightarrow{%(X)sD} = %(y)s\\overrightarrow{%(X)s%(Y)s} + %(z)s\\overrightarrow{%(X)s%(Z)s}$\\\\ \n'
            '$\\Leftrightarrow (%(y)s + %(z)s)^2\\overrightarrow{%(X)sD}^2 = \\left(%(y)s\\overrightarrow{%(X)s%(Y)s}\\right)^2 + 2%(y)s%(z)s\\overrightarrow{%(X)s%(Y)s}\\cdot\\overrightarrow{%(X)s%(Z)s} + \\left(%(z)s\\overrightarrow{%(X)s%(Z)s}\\right)^2$\\\\ \n'
            '$\\Leftrightarrow (%(y)s + %(z)s)^2\\overrightarrow{%(X)sD}^2 = %(y)s^2%(z)s^2 + 2%(y)s%(z)s\\cdot\\dfrac{1}{2}\\left(%(z)s^2 + %(y)s^2 - %(x)s^2\\right) + %(z)s^2%(y)s^2 \\Leftrightarrow \\overrightarrow{%(X)sD}^2 = \\dfrac{%(y)s%(z)s}{(%(y)s + %(z)s)^2}(%(y)s + %(z)s - %(x)s)(%(y)s + %(z)s + %(x)s)$.\\\\ \n'
            'Hay $\\overrightarrow{%(X)sD}^2 = \\dfrac{4%(y)s%(z)s}{(%(y)s + %(z)s)^2}p(p - %(x)s)$ (với $p = \\dfrac{a + b + c}{2}$ là nửa chu vi tam giác $ABC$).\n'
            '\\end{enumEX}\n'
            %d
        )
    elif dang=='2':
        triples=[(6,7,5),(7,8,5),(7,8,4),(8,9,5),(8,9,6),(6,7,4),(9,10,6),(7,9,6),(8,10,7)]
        a0,b0,c0=random.choice(triples)
        tich_vh=Rational(c0**2+b0**2-a0**2,2)
        cosA=Rational(c0**2+b0**2-a0**2,2*b0*c0)
        AM2=Rational(2*(b0**2+c0**2)-a0**2,4)
        frac_cb=Rational(c0,b0)
        nc=frac_cb.p
        db=frac_cb.q
        tong_bc=db+nc
        vp_AD=int(db**2*c0**2+2*db*nc*tich_vh+nc**2*b0**2)
        AD2=Rational(vp_AD,tong_bc**2)
        ti_so_str=f'\\dfrac{{{c0}}}{{{b0}}}' if math.gcd(c0,b0)==1 else f'\\dfrac{{{c0}}}{{{b0}}} = {latex(frac_cb)}'
        db_vec='\\overrightarrow{AB}' if db==1 else f'{db}\\overrightarrow{{AB}}'
        nc_vec='\\overrightarrow{AC}' if nc==1 else f'{nc}\\overrightarrow{{AC}}'
        db_sq_ab='AB^2' if db==1 else f'{db}^2 AB^2'
        nc_sq_ac='AC^2' if nc==1 else f'{nc}^2 AC^2'
        db_sq_c0=f'{c0}^2' if db==1 else f'{db}^2\\cdot {c0}^2'
        nc_sq_b0=f'{b0}^2' if nc==1 else f'{nc}^2\\cdot {b0}^2'
        sc=5.2/a0
        cosB=(a0**2+c0**2-b0**2)/(2*a0*c0)
        sinB=math.sqrt(1-cosB**2)
        xA=round(c0*sc*cosB,2)
        yA=round(c0*sc*sinB,2)
        xM=round(a0*sc/2,2)
        xD=round(a0*sc*c0/(b0+c0),2)
        hinhve=(
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line join=round, line cap=round, line width=1pt]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5.2,0);\n'
            '\\coordinate (A) at (%s,%s);\n'
            '\\coordinate (D) at (%s,0);\n'
            '\\coordinate (M) at (%s,0);\n'
            '\\draw (A)--(B)--(C)--cycle (A)--(D) (A)--(M);\n'
            '\\foreach \\p/\\pos in {A/above,B/left,C/right,D/below,M/below}{\\fill (\\p) circle (1.5pt) node[\\pos] {$\\p$};}\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
            %(xA,yA,xD,xM)
        )
        d2={'a0':a0,'b0':b0,'c0':c0,'bc':b0*c0,'tich_vh':latex(tich_vh),'cosA':latex(cosA),'AM2':latex(AM2),'ti_so_str':ti_so_str,'frac_cb':latex(frac_cb),'tong_bc':tong_bc,'tong_bc_sq':tong_bc**2,'db_vec':db_vec,'nc_vec':nc_vec,'db_sq_ab':db_sq_ab,'nc_sq_ac':nc_sq_ac,'db_sq_c0':db_sq_c0,'nc_sq_b0':nc_sq_b0,'haidbnc':2*db*nc,'vp_AD':vp_AD,'AD2':latex(AD2)}
        noidungcauhoi=(
            'Cho tam giác $ABC$ có $BC = %(a0)s$, $CA = %(b0)s$, $AB = %(c0)s$. $M$ là trung điểm của $BC$, $D$ là chân đường phân giác trong góc $A$. \\\\ \n'
            'a) Tính $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}$ từ đó suy ra $\\cos A$. \\\\ \n'
            'b) Tính $\\overrightarrow{AM}^2$ và $\\overrightarrow{AD}^2$. \n'
            %d2
        )
        loigiai_text=(
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{AC} = \\dfrac{1}{2}\\left[\\overrightarrow{AB}^2 + \\overrightarrow{AC}^2 - \\left(\\overrightarrow{AB} - \\overrightarrow{AC}\\right)^2\\right] = \\dfrac{1}{2}\\left[AB^2 + AC^2 - CB^2\\right] = \\dfrac{1}{2}\\left(%(c0)s^2 + %(b0)s^2 - %(a0)s^2\\right) = %(tich_vh)s$.\\\\ \n'
            'Mặt khác $\\overrightarrow{AB}\\cdot\\overrightarrow{AC} = AB\\cdot AC\\cos A = %(c0)s\\cdot %(b0)s\\cos A = %(bc)s\\cos A$.\\\\ \n'
            'Suy ra $%(bc)s\\cos A = %(tich_vh)s \\Rightarrow \\cos A = %(cosA)s$.\n'
            '\\item Vì $M$ là trung điểm của $BC$ nên $\\overrightarrow{AM} = \\dfrac{1}{2}\\left(\\overrightarrow{AB} + \\overrightarrow{AC}\\right)$.\\\\ \n'
            'Suy ra $\\overrightarrow{AM}^2 = \\dfrac{1}{4}\\left(\\overrightarrow{AB} + \\overrightarrow{AC}\\right)^2 = \\dfrac{1}{4}\\left(\\overrightarrow{AB}^2 + 2\\overrightarrow{AB}\\cdot\\overrightarrow{AC} + \\overrightarrow{AC}^2\\right)$.\\\\ \n'
            'Theo câu a) ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{AC} = %(tich_vh)s$ nên $\\overrightarrow{AM}^2 = \\dfrac{1}{4}\\left(%(c0)s^2 + 2\\cdot %(tich_vh)s + %(b0)s^2\\right) = %(AM2)s$.\\\\ \n'
            'Theo tính chất đường phân giác thì $\\dfrac{BD}{DC} = \\dfrac{AB}{AC} = %(ti_so_str)s \\Rightarrow \\overrightarrow{BD} = \\dfrac{BD}{DC}\\overrightarrow{DC} = %(frac_cb)s\\overrightarrow{DC}$ $(*)$.\\\\ \n'
            'Mặt khác $\\overrightarrow{BD} = \\overrightarrow{AD} - \\overrightarrow{AB}$ và $\\overrightarrow{DC} = \\overrightarrow{AC} - \\overrightarrow{AD}$ thay vào $(*)$ ta được\\\\ \n'
            '$\\overrightarrow{AD} - \\overrightarrow{AB} = %(frac_cb)s\\left(\\overrightarrow{AC} - \\overrightarrow{AD}\\right) \\Leftrightarrow %(tong_bc)s\\overrightarrow{AD} = %(db_vec)s + %(nc_vec)s$\\\\ \n'
            '$\\Leftrightarrow %(tong_bc)s^2\\overrightarrow{AD}^2 = %(db_sq_ab)s + %(haidbnc)s\\overrightarrow{AB}\\cdot\\overrightarrow{AC} + %(nc_sq_ac)s$\\\\ \n'
            '$\\Leftrightarrow %(tong_bc_sq)s\\overrightarrow{AD}^2 = %(db_sq_c0)s + %(haidbnc)s\\cdot %(tich_vh)s + %(nc_sq_b0)s = %(vp_AD)s \\Leftrightarrow \\overrightarrow{AD}^2 = %(AD2)s$.\n'
            '\\end{enumEX}\n'
            %d2
        )
    noidungcauhoi=chuan_dau(noidungcauhoi)
    loigiai=hinhve+chuan_dau(loigiai_text)
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
