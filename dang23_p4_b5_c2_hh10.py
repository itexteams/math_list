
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


def bt_dang23_p4_b5_c2_hh10(self):
    def fmt_num(n):
        return '(%d)'%n if n<0 else '%d'%n
    def fmt_dot(a1,a2,b1,b2):
        return '%s\\cdot %s+%s\\cdot %s'%(fmt_num(a1),fmt_num(a2),fmt_num(b1),fmt_num(b2))
    lisdang=['1','2','3']
    dang=random.choice(lisdang)
    while True:
        xB=randint(-5,5)
        yB=randint(-5,5)
        p=random.choice([-4,-3,-2,-1,1,2,3,4])
        q=random.choice([-4,-3,-2,-1,1,2,3,4])
        if abs(p)==abs(q):
            continue
        k1=random.choice([1,2])
        k2=random.choice([1,2])
        s=random.choice([-1,1])
        if dang=='1':
            vx,vy=(-p-q,p-q) if s==1 else (q-p,-p-q)
            if random.choice([0,1])==0:
                xBA,yBA=k1*vx,k1*vy
                xBC,yBC=k2*p,k2*q
            else:
                xBA,yBA=k1*p,k1*q
                xBC,yBC=k2*vx,k2*vy
        elif dang=='2':
            vx,vy=(p-q,p+q) if s==1 else (p+q,q-p)
            if random.choice([0,1])==0:
                xBA,yBA=k1*vx,k1*vy
                xBC,yBC=k2*p,k2*q
            else:
                xBA,yBA=k1*p,k1*q
                xBC,yBC=k2*vx,k2*vy
        else:
            xBA,yBA=k1*p,k1*q
            xBC,yBC=-s*k2*q,s*k2*p
        xA,yA=xB+xBA,yB+yBA
        xC,yC=xB+xBC,yB+yBC
        xAB,yAB=xB-xA,yB-yA
        xAC,yAC=xC-xA,yC-yA
        if xAC!=0 and yAC!=0 and xBA!=0 and yBA!=0 and xBC!=0 and yBC!=0:
            break
    dot_val=xBA*xBC+yBA*yBC
    r1x,r1y=xBA**2,yBA**2
    r2x,r2y=xBC**2,yBC**2
    prod_r=(r1x+r1y)*(r2x+r2y)
    S_val=Rational(abs(xAB*yAC-yAB*xAC),2)
    noidungcauhoi=('Cho các điểm $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$.\\\\\n'
                   'a) Chứng minh ba điểm $A, B, C$ không thẳng hàng.\\\\\n'
                   'b) Tính góc $B$ và diện tích tam giác $ABC$.\n'%(xA,yA,xB,yB,xC,yC))
    lg_a='\\item Ta có $\\overrightarrow{AB}=(%d;%d)$, $\\overrightarrow{AC}=(%d;%d)$. Vì $\\frac{%d}{%d}\\neq\\frac{%d}{%d}$ nên ba điểm $A, B, C$ không thẳng hàng.\n'%(xAB,yAB,xAC,yAC,xAB,xAC,yAB,yAC)
    if dang=='1':
        lg_b=('\\item Ta có $\\overrightarrow{BA}=(%d;%d)$, $\\overrightarrow{BC}=(%d;%d)$.\\\\\n'
              'Do đó $\\cos B=\\cos(\\overrightarrow{BA},\\overrightarrow{BC})=\\frac{%s}{\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}}=\\frac{%d}{\\sqrt{%d}}=-\\frac{\\sqrt{2}}{2}$ nên $B=135^\\circ$.\\\\\n'
              'Hạ đường cao $AH$ ta có $S=\\frac{1}{2}BC\\cdot AB\\cdot\\sin 45^\\circ=\\frac{1}{2}\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}\\cdot\\frac{\\sqrt{2}}{2}=%s$.\n'%(xBA,yBA,xBC,yBC,fmt_dot(xBA,xBC,yBA,yBC),r1x,r1y,r2x,r2y,dot_val,prod_r,r2x,r2y,r1x,r1y,latex(S_val)))
    elif dang=='2':
        lg_b=('\\item Ta có $\\overrightarrow{BA}=(%d;%d)$, $\\overrightarrow{BC}=(%d;%d)$.\\\\\n'
              'Do đó $\\cos B=\\cos(\\overrightarrow{BA},\\overrightarrow{BC})=\\frac{%s}{\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}}=\\frac{%d}{\\sqrt{%d}}=\\frac{\\sqrt{2}}{2}$ nên $B=45^\\circ$.\\\\\n'
              'Diện tích tam giác $ABC$ là $S=\\frac{1}{2}BC\\cdot AB\\cdot\\sin 45^\\circ=\\frac{1}{2}\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}\\cdot\\frac{\\sqrt{2}}{2}=%s$.\n'%(xBA,yBA,xBC,yBC,fmt_dot(xBA,xBC,yBA,yBC),r1x,r1y,r2x,r2y,dot_val,prod_r,r2x,r2y,r1x,r1y,latex(S_val)))
    else:
        lg_b=('\\item Ta có $\\overrightarrow{BA}=(%d;%d)$, $\\overrightarrow{BC}=(%d;%d)$.\\\\\n'
              'Do đó $\\cos B=\\cos(\\overrightarrow{BA},\\overrightarrow{BC})=\\frac{%s}{\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}}=0$ nên $B=90^\\circ$.\\\\\n'
              'Vì tam giác $ABC$ vuông tại $B$ nên $S=\\frac{1}{2}BC\\cdot AB=\\frac{1}{2}\\sqrt{%d+%d}\\cdot\\sqrt{%d+%d}=%s$.\n'%(xBA,yBA,xBC,yBC,fmt_dot(xBA,xBC,yBA,yBC),r1x,r1y,r2x,r2y,r2x,r2y,r1x,r1y,latex(S_val)))
    loigiai='\\begin{enumEX}[a)]{1}\n'+lg_a+lg_b+'\\end{enumEX}\n'
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
