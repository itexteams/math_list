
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


def bt_dang16_p4_b5_c2_hh10(self):
    def chuan_dau(s):
        return s.replace('- -', '+ ').replace('+ -', '- ').replace('--', '+').replace('+-', '-')
    lisdang=['1','2']
    dang=random.choice(lisdang)
    a=symbols('a',positive=True)
    if dang=='1':
        bo_so=[(1,3,2),(2,6,4),(3,9,6),(4,5,6),(1,8,3),(9,16,15)]
        x0,y0,h0=random.choice(bo_so)
        AD=x0*a
        BC=y0*a
        AB=h0*a
        x_num,y_num,h_num=float(x0),float(y0),float(h0)
    elif dang=='2':
        bo_so=[(2,3,sqrt(3)),(4,6,2*sqrt(3)),(6,9,3*sqrt(3)),(1,5,3*sqrt(3))]
        x0,y0,h0=random.choice(bo_so)
        AD=x0*a
        BC=y0*a
        AB=sp.simplify(h0*a)
        x_num,y_num,h_num=float(x0),float(y0),float(h0.evalf())
    r_BC_BE=Rational(y0,x0)
    AB2=sp.simplify(AB**2)
    AD2=sp.simplify(AD**2)
    kq_AB_CD=sp.simplify(-AB2)
    kq_BC_BD=sp.simplify(BC*AD)
    kq_AC_BD=sp.simplify(BC*AD-AB2)
    HI=sp.simplify((AD+BC)/2)
    HI_AD=sp.simplify(HI*AD)
    HA_AB=sp.simplify(-Rational(1,2)*AB2)
    tich_AI_BD=sp.simplify(HI_AD+HA_AB)
    sc=min(5.0/y_num,3.6/h_num)
    xD=round(x_num*sc,2)
    xC=round(y_num*sc,2)
    yB=round(h_num*sc,2)
    yH=round(yB/2,2)
    xI=round((xD+xC)/2,2)
    hinhve=(
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line join=round, line cap=round, line width=1pt]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (D) at (%s,0);\n'
        '\\coordinate (B) at (0,%s);\n'
        '\\coordinate (C) at (%s,%s);\n'
        '\\coordinate (E) at (%s,%s);\n'
        '\\coordinate (H) at (0,%s);\n'
        '\\coordinate (I) at (%s,%s);\n'
        '\\draw (A)--(B)--(C)--(D)--cycle (D)--(E) (B)--(D) (H)--(I) (A)--(I);\n'
        '\\foreach \\p/\\pos in {A/left,B/above,C/right,D/below right,E/above,H/left,I/right}{\\fill (\\p) circle (1.5pt) node[\\pos] {$\\p$};}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        %(xD,yB,xC,yB,xD,yB,yH,xI,yH)
    )
    d={'BC':latex(BC),'AD':latex(AD),'AB':latex(AB),'AB2':latex(AB2),'AD2':latex(AD2),'r':latex(r_BC_BE),'kq_AB_CD':latex(kq_AB_CD),'kq_BC_BD':latex(kq_BC_BD),'kq_AC_BD':latex(kq_AC_BD),'HI':latex(HI),'HI_AD':latex(HI_AD),'HA_AB':latex(HA_AB),'tich_AI_BD':latex(tich_AI_BD)}
    noidungcauhoi=(
        'Cho hình thang $ABCD$ có đáy lớn $BC = %(BC)s$, đáy nhỏ $AD = %(AD)s$, đường cao $AB = %(AB)s$. \\\\ \n'
        'a) Tính $\\overrightarrow{AB}\\cdot\\overrightarrow{CD}$; $\\overrightarrow{BC}\\cdot\\overrightarrow{BD}$; $\\overrightarrow{AC}\\cdot\\overrightarrow{BD}$. \\\\ \n'
        'b) Gọi $I$ là trung điểm của $CD$. Hãy tính góc giữa $AI$ và $BD$. \n'
        %d
    )
    if dang=='1':
        ket_b='Vậy $\\overrightarrow{AI}\\cdot\\overrightarrow{BD} = %(HI_AD)s + %(HA_AB)s = 0 \\Rightarrow \\overrightarrow{AI} \\perp \\overrightarrow{BD} \\Rightarrow$ góc giữa $AI$ và $BD$ bằng $90^\\circ$.\n' %d
    elif dang=='2':
        AH=sp.simplify(AB/2)
        AH2=sp.simplify(AH**2)
        HI2=sp.simplify(HI**2)
        AI=sp.simplify(sqrt(AH2+HI2))
        BD=sp.simplify(sqrt(AB2+AD2))
        cos_g=sp.simplify(sp.Abs(tich_AI_BD)/(AI*BD))
        d2={'HI_AD':latex(HI_AD),'HA_AB':latex(HA_AB),'tich_AI_BD':latex(tich_AI_BD),'AH2':latex(AH2),'HI2':latex(HI2),'AI':latex(AI),'AB2':latex(AB2),'AD2':latex(AD2),'BD':latex(BD),'cos_g':latex(cos_g)}
        ket_b=(
            'Suy ra $\\overrightarrow{AI}\\cdot\\overrightarrow{BD} = %(HI_AD)s + %(HA_AB)s = %(tich_AI_BD)s$.\\\\ \n'
            'Ta có $\\triangle AHI$ vuông tại $H$ nên $AI = \\sqrt{AH^2 + HI^2} = \\sqrt{%(AH2)s + %(HI2)s} = %(AI)s$.\\\\ \n'
            'Tam giác $ABD$ vuông tại $A$ nên $BD = \\sqrt{AB^2 + AD^2} = \\sqrt{%(AB2)s + %(AD2)s} = %(BD)s$.\\\\ \n'
            'Do đó $\\cos\\left(AI, BD\\right) = \\dfrac{\\left|\\overrightarrow{AI}\\cdot\\overrightarrow{BD}\\right|}{AI\\cdot BD} = \\dfrac{\\left|%(tich_AI_BD)s\\right|}{%(AI)s\\cdot %(BD)s} = %(cos_g)s \\Rightarrow$ góc giữa $AI$ và $BD$ bằng $60^\\circ$.\n'
            %d2
        )
    loigiai_text=(
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dựng $DE \\perp BC$, $E \\in BC \\Rightarrow ABED$ là hình chữ nhật, do đó $BE = AD = %(AD)s$, $DE = AB = %(AB)s$ và $\\overrightarrow{AB} = \\overrightarrow{DE}$.\\\\ \n'
        'Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{CD} = \\overrightarrow{DE}\\cdot\\overrightarrow{CD} = -\\overrightarrow{DE}\\cdot\\overrightarrow{DC} = -\\left|\\overrightarrow{DE}\\right|\\cdot\\left|\\overrightarrow{DC}\\right|\\cdot\\cos\\left(\\overrightarrow{DE},\\overrightarrow{DC}\\right) = -DE\\cdot DC\\cdot\\dfrac{DE}{DC} = -DE^2 = %(kq_AB_CD)s$.\\\\ \n'
        '$\\overrightarrow{BC}\\cdot\\overrightarrow{BD} = %(r)s\\overrightarrow{BE}\\cdot\\overrightarrow{BD} = %(r)s\\cdot\\left|\\overrightarrow{BE}\\right|\\cdot\\left|\\overrightarrow{BD}\\right|\\cdot\\cos\\widehat{DBE} = %(r)s\\cdot BE\\cdot BD\\cdot\\dfrac{BE}{BD} = %(r)s\\cdot BE^2 = %(kq_BC_BD)s$.\\\\ \n'
        '$\\overrightarrow{AC}\\cdot\\overrightarrow{BD} = \\left(\\overrightarrow{BC} - \\overrightarrow{BA}\\right)\\left(\\overrightarrow{AD} - \\overrightarrow{AB}\\right) = \\overrightarrow{BC}\\cdot\\overrightarrow{AD} - \\underbrace{\\overrightarrow{BC}\\cdot\\overrightarrow{AB}}_{0} - \\underbrace{\\overrightarrow{BA}\\cdot\\overrightarrow{AD}}_{0} + \\overrightarrow{BA}\\cdot\\overrightarrow{AB}$\\\\ \n'
        '$= \\left|\\overrightarrow{BC}\\right|\\cdot\\left|\\overrightarrow{AD}\\right|\\cdot\\cos 0^\\circ - \\overrightarrow{AB}^2 = BC\\cdot AD - AB^2 = %(BC)s\\cdot %(AD)s - %(AB2)s = %(kq_AC_BD)s$\\\\ \n'
        '(Vì $\\overrightarrow{BC} \\perp \\overrightarrow{AB} \\Rightarrow \\overrightarrow{BC}\\cdot\\overrightarrow{AB} = 0$; $\\overrightarrow{BA} \\perp \\overrightarrow{AD} \\Rightarrow \\overrightarrow{BA}\\cdot\\overrightarrow{AD} = 0$). \n'
        '\\item Gọi $H$ là trung điểm của $AB$ suy ra $HI$ là đường trung bình của hình thang $ABCD$.\\\\ \n'
        'Do đó $HI = \\dfrac{AD + BC}{2} = %(HI)s$.\\\\ \n'
        'Ta có $\\overrightarrow{AI}\\cdot\\overrightarrow{BD} = \\left(\\overrightarrow{HI} - \\overrightarrow{HA}\\right)\\left(\\overrightarrow{AD} - \\overrightarrow{AB}\\right) = \\overrightarrow{HI}\\cdot\\overrightarrow{AD} - \\underbrace{\\overrightarrow{HI}\\cdot\\overrightarrow{AB}}_{0} - \\underbrace{\\overrightarrow{HA}\\cdot\\overrightarrow{AD}}_{0} + \\overrightarrow{HA}\\cdot\\overrightarrow{AB}$.\\\\ \n'
        'Mặt khác $\\overrightarrow{HI}\\cdot\\overrightarrow{AD} = HI\\cdot AD\\cdot\\cos 0^\\circ = %(HI)s\\cdot %(AD)s = %(HI_AD)s$;\\\\ \n'
        '$\\overrightarrow{HI}\\cdot\\overrightarrow{AB} = 0$ (do $\\overrightarrow{HI} \\perp \\overrightarrow{AB}$); $\\overrightarrow{HA}\\cdot\\overrightarrow{AD} = 0$ (do $\\overrightarrow{HA} \\perp \\overrightarrow{AD}$); $\\overrightarrow{HA}\\cdot\\overrightarrow{AB} = \\dfrac{1}{2}\\overrightarrow{BA}\\cdot\\overrightarrow{AB} = -\\dfrac{1}{2}\\overrightarrow{AB}^2 = %(HA_AB)s$.\\\\ \n'
        %d
    )+ket_b+'\\end{enumEX}\n'
    noidungcauhoi=chuan_dau(noidungcauhoi)
    loigiai=hinhve+chuan_dau(loigiai_text)
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
