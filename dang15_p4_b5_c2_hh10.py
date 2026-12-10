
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


def bt_dang15_p4_b5_c2_hh10(self):
    def chuan_dau(s):
        return s.replace('- -', '+').replace('+ -', '-').replace('--', '+').replace('+-', '-')
    def hs_vec(val,vec_str):
        if val==1:
            return vec_str
        if val==-1:
            return '-'+vec_str
        return latex(val)+vec_str
    def ghep_vec(c1,v1,c2,v2):
        s1=hs_vec(c1,v1)
        if c2>0:
            return s1+' + '+hs_vec(c2,v2)
        return s1+' - '+hs_vec(-c2,v2)
    lisdang=['1','2']
    dang=random.choice(lisdang)
    a=symbols('a',positive=True)
    dim_pairs=[(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(3,4),(2,5)]
    k1,k2=random.choice(dim_pairs)
    m_pairs=[(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(4,1)]
    n_pairs=[(3,1),(2,1),(4,1),(1,2),(1,3),(1,4),(3,2),(2,3)]
    while True:
        m1,m2=random.choice(m_pairs)
        n1,n2=random.choice(n_pairs)
        rM=Rational(m2,m1+m2)
        rN=Rational(n2,n1+n2)
        if rM!=rN:
            break
    AB=k1*a
    AD=k2*a
    dk_N=hs_vec(n1,'\\overrightarrow{NA}')+' + '+hs_vec(n2,'\\overrightarrow{NC}')+' = \\overrightarrow{0}'
    if dang=='1':
        canh_M='AB'
        dk_M=hs_vec(m1,'\\overrightarrow{AM}')+' = '+hs_vec(m2,'\\overrightarrow{MB}')
        c1=rN-rM
        c2=rN
    elif dang=='2':
        canh_M='AD'
        dk_M=hs_vec(m1,'\\overrightarrow{AM}')+' = '+hs_vec(m2,'\\overrightarrow{MD}')
        c1=rN
        c2=rN-rM
    D=(c1.q*c2.q)//math.gcd(c1.q,c2.q)
    A1=int(c1*D)
    A2=int(c2*D)
    vec_raw=ghep_vec(c1,'\\overrightarrow{AB}',c2,'\\overrightarrow{AD}')
    vec_fac=ghep_vec(A1,'\\overrightarrow{AB}',A2,'\\overrightarrow{AD}')
    A1_sq=A1**2
    A2_sq=A2**2
    cross=2*A1*A2
    term_ab='AB^2' if A1_sq==1 else f'{A1_sq}AB^2'
    term_cross=f'+ {cross}\\overrightarrow{{AB}}\\cdot\\overrightarrow{{AD}}' if cross>0 else f'- {-cross}\\overrightarrow{{AB}}\\cdot\\overrightarrow{{AD}}'
    term_ad='+ AD^2' if A2_sq==1 else f'+ {A2_sq}AD^2'
    zero_str='+ 0' if cross>0 else '- 0'
    t1=A1_sq*k1**2*a**2
    t2=A2_sq*k2**2*a**2
    MN2=Rational(A1_sq*k1**2+A2_sq*k2**2,D**2)*a**2
    MN=sp.simplify(sqrt(MN2))
    d={'AB':latex(AB),'AD':latex(AD),'canh_M':canh_M,'dk_M':dk_M,'dk_N':dk_N,'rN':latex(rN),'rM':latex(rM),'vec_raw':vec_raw,'D':D,'D2':D**2,'vec_fac':vec_fac,'term_ab':term_ab,'term_cross':term_cross,'term_ad':term_ad,'t1':latex(t1),'zero_str':zero_str,'t2':latex(t2),'MN2':latex(MN2),'MN':latex(MN)}
    noidungcauhoi=(
        'Cho hình chữ nhật $ABCD$ có $AB = %(AB)s$, $AD = %(AD)s$. Gọi $M, N$ là các điểm lần lượt thuộc cạnh $%(canh_M)s$ và đường chéo $AC$ sao cho $%(dk_M)s$ và $%(dk_N)s$. Tính độ dài của đoạn thẳng $MN$ theo $a$. \n'
        %d
    )
    loigiai_text=(
        'Ta có $\\overrightarrow{MN} = \\overrightarrow{AN} - \\overrightarrow{AM} = %(rN)s\\overrightarrow{AC} - %(rM)s\\overrightarrow{%(canh_M)s}$\\\\ \n'
        '$= %(rN)s\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right) - %(rM)s\\overrightarrow{%(canh_M)s} = %(vec_raw)s = \\dfrac{1}{%(D)s}\\left(%(vec_fac)s\\right)$.\\\\ \n'
        'Ta có: $MN^2 = \\dfrac{1}{%(D2)s}\\left(%(term_ab)s %(term_cross)s %(term_ad)s\\right) = \\dfrac{1}{%(D2)s}\\left(%(t1)s %(zero_str)s + %(t2)s\\right) = %(MN2)s \\Rightarrow MN = %(MN)s$.\n'
        %d
    )
    noidungcauhoi=chuan_dau(noidungcauhoi)
    loigiai=chuan_dau(loigiai_text)
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
