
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


def bt_dang21_p4_b5_c2_hh10(self):
    def chuan_dau(s):
        return s.replace('- -', '+').replace('+ -', '-').replace('--', '+').replace('+-', '-')
    lisdang=['1','2']
    dang=random.choice(lisdang)
    a=symbols('a',positive=True)
    pairs=[(1,2),(2,3),(2,4),(3,4),(3,5),(3,6),(4,5),(4,6),(4,7),(5,7),(5,8)]
    k1,k2=random.choice(pairs)
    if dang=='1':
        AB=k1*a
        BC=k2*a
        CA=sp.simplify(sqrt(BC**2-AB**2))
        AB_bp='a^2' if k1==1 else f'({k1}a)^2'
        BC_bp=f'({k2}a)^2'
        tich_BA_BC_hs=sp.simplify(AB*BC)
        cos_ABC=Rational(k1,k2)
        tich_BA_BC=sp.simplify(AB*BC*cos_ABC)
        tich_BC_CA=sp.simplify(-CA**2)
        gt_bieuthuc=sp.simplify(-Rational(1,2)*(AB**2+BC**2+CA**2))
        ab_val=float(k1)
        ca_val=math.sqrt(k2**2-k1**2)
        noidungcauhoi=(
            'Cho tam giác $ABC$ vuông tại $A$ có $AB = %s$, $BC = %s$ và $G$ là trọng tâm. \\\\ \n'
            'a) Tính các tích vô hướng: $\\overrightarrow{BA}\\cdot\\overrightarrow{BC}$; $\\overrightarrow{BC}\\cdot\\overrightarrow{CA}$. \\\\ \n'
            'b) Tính giá trị của biểu thức $\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB}$. \n'
            %(latex(AB),latex(BC))
        )
        loigiai_text=(
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Theo định nghĩa tích vô hướng ta có $\\overrightarrow{BA}\\cdot\\overrightarrow{BC} = \\left|\\overrightarrow{BA}\\right|\\cdot\\left|\\overrightarrow{BC}\\right|\\cos\\left(\\overrightarrow{BA},\\overrightarrow{BC}\\right) = %s\\cos\\left(\\overrightarrow{BA},\\overrightarrow{BC}\\right)$.\\\\ \n'
            'Mặt khác $\\cos\\left(\\overrightarrow{BA},\\overrightarrow{BC}\\right) = \\cos\\widehat{ABC} = \\dfrac{%s}{%s} = %s$ nên $\\overrightarrow{BA}\\cdot\\overrightarrow{BC} = %s$.\\\\ \n'
            'Ta có $\\overrightarrow{BC}\\cdot\\overrightarrow{CA} = -\\overrightarrow{CB}\\cdot\\overrightarrow{CA} = -\\left|\\overrightarrow{CB}\\right|\\cdot\\left|\\overrightarrow{CA}\\right|\\cos\\widehat{ACB}$.\\\\ \n'
            'Theo định lý Pitago ta có $CA = \\sqrt{%s - %s} = %s \\Rightarrow \\overrightarrow{BC}\\cdot\\overrightarrow{CA} = -%s\\cdot %s\\cdot\\dfrac{%s}{%s} = %s$.\n'
            '\\item Từ $\\overrightarrow{AB} + \\overrightarrow{BC} + \\overrightarrow{CA} = \\overrightarrow{0}$ và hằng đẳng thức\\\\ \n'
            '$\\left(\\overrightarrow{AB} + \\overrightarrow{BC} + \\overrightarrow{CA}\\right)^2 = AB^2 + BC^2 + CA^2 + 2\\left(\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB}\\right)$\\\\ \n'
            'Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB} = -\\dfrac{1}{2}\\left(AB^2 + BC^2 + CA^2\\right) = %s$.\n'
            '\\end{enumEX}\n'
            %(latex(tich_BA_BC_hs),latex(AB),latex(BC),latex(cos_ABC),latex(tich_BA_BC),BC_bp,AB_bp,latex(CA),latex(CA),latex(BC),latex(CA),latex(BC),latex(tich_BC_CA),latex(gt_bieuthuc))
        )
    elif dang=='2':
        CA=k1*a
        BC=k2*a
        AB=sp.simplify(sqrt(BC**2-CA**2))
        CA_bp='a^2' if k1==1 else f'({k1}a)^2'
        BC_bp=f'({k2}a)^2'
        tich_BA_BC=sp.simplify(AB**2)
        tich_CB_CA_hs=sp.simplify(BC*CA)
        cos_ACB=Rational(k1,k2)
        tich_BC_CA=sp.simplify(-CA**2)
        gt_bieuthuc=sp.simplify(-Rational(1,2)*(AB**2+BC**2+CA**2))
        ab_val=math.sqrt(k2**2-k1**2)
        ca_val=float(k1)
        noidungcauhoi=(
            'Cho tam giác $ABC$ vuông tại $A$ có $AC = %s$, $BC = %s$ và $G$ là trọng tâm. \\\\ \n'
            'a) Tính các tích vô hướng: $\\overrightarrow{BA}\\cdot\\overrightarrow{BC}$; $\\overrightarrow{BC}\\cdot\\overrightarrow{CA}$. \\\\ \n'
            'b) Tính giá trị của biểu thức $\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB}$. \n'
            %(latex(CA),latex(BC))
        )
        loigiai_text=(
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Theo định lý Pitago ta có $AB = \\sqrt{%s - %s} = %s$.\\\\ \n'
            'Theo định nghĩa tích vô hướng ta có $\\overrightarrow{BA}\\cdot\\overrightarrow{BC} = \\left|\\overrightarrow{BA}\\right|\\cdot\\left|\\overrightarrow{BC}\\right|\\cos\\left(\\overrightarrow{BA},\\overrightarrow{BC}\\right) = %s\\cdot %s\\cdot\\dfrac{%s}{%s} = %s$.\\\\ \n'
            'Ta có $\\overrightarrow{BC}\\cdot\\overrightarrow{CA} = -\\overrightarrow{CB}\\cdot\\overrightarrow{CA} = -\\left|\\overrightarrow{CB}\\right|\\cdot\\left|\\overrightarrow{CA}\\right|\\cos\\widehat{ACB} = -%s\\cos\\widehat{ACB}$.\\\\ \n'
            'Mặt khác $\\cos\\widehat{ACB} = \\dfrac{%s}{%s} = %s$ nên $\\overrightarrow{BC}\\cdot\\overrightarrow{CA} = %s$.\n'
            '\\item Từ $\\overrightarrow{AB} + \\overrightarrow{BC} + \\overrightarrow{CA} = \\overrightarrow{0}$ và hằng đẳng thức\\\\ \n'
            '$\\left(\\overrightarrow{AB} + \\overrightarrow{BC} + \\overrightarrow{CA}\\right)^2 = AB^2 + BC^2 + CA^2 + 2\\left(\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB}\\right)$\\\\ \n'
            'Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{BC} + \\overrightarrow{BC}\\cdot\\overrightarrow{CA} + \\overrightarrow{CA}\\cdot\\overrightarrow{AB} = -\\dfrac{1}{2}\\left(AB^2 + BC^2 + CA^2\\right) = %s$.\n'
            '\\end{enumEX}\n'
            %(BC_bp,CA_bp,latex(AB),latex(AB),latex(BC),latex(AB),latex(BC),latex(tich_BA_BC),latex(tich_CB_CA_hs),latex(CA),latex(BC),latex(cos_ACB),latex(tich_BC_CA),latex(gt_bieuthuc))
        )
    scale_len=4.2/max(ab_val,ca_val)
    xB=round(ab_val*scale_len,2)
    yC=round(ca_val*scale_len,2)
    xM=round(xB/2,2)
    yM=round(yC/2,2)
    xG=round(xB/3,2)
    yG=round(yC/3,2)
    hinhve=(
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line join=round, line cap=round, line width=1pt]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (%s,0);\n'
        '\\coordinate (C) at (0,%s);\n'
        '\\coordinate (M) at (%s,%s);\n'
        '\\coordinate (N) at (0,%s);\n'
        '\\coordinate (P) at (%s,0);\n'
        '\\coordinate (G) at (%s,%s);\n'
        '\\draw (A)--(B)--(C)--cycle (A)--(M) (B)--(N) (C)--(P);\n'
        '\\foreach \\p/\\pos in {A/left,B/right,C/above,M/above right,N/left,P/below,G/left}{\\fill (\\p) circle (1.5pt) node[\\pos] {$\\p$};}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        %(xB,yC,xM,yM,yM,xM,xG,yG)
    )
    noidungcauhoi=chuan_dau(noidungcauhoi)
    loigiai=hinhve+chuan_dau(loigiai_text)
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
