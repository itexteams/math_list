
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


def bt_dang17_p4_b5_c2_hh10(self):
    def chuan_dau(s):
        return s.replace('- -', '+').replace('+ -', '-').replace('--', '+').replace('+-', '-')
    def hs_vec(val,vec_str):
        if val==1:
            return vec_str
        if val==-1:
            return '-'+vec_str
        return latex(val)+vec_str
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        a=symbols('a',positive=True)
        k=random.choice([1,2,3,4,5])
        n=random.choice([2,3,4])
        p=random.choice([1,2,3])
        qr_list=[(1,1),(2,1)] if n==2 else [(1,1),(2,1),(1,2),(2,2)]
        q,r=random.choice(qr_list)
        L=k*a
        L_bp='a^2' if k==1 else f'({k}a)^2'
        AC=sp.simplify(L*sqrt(2))
        kq_a=sp.simplify(p*L**2)
        p_str='' if p==1 else str(p)
        p_dot='' if p==1 else f'{p}\\cdot '
        q_str='' if q==1 else str(q)
        r_str='' if r==1 else str(r)
        m_desc='$M$ là trung điểm của $AB$' if n==2 else f'$M$ thuộc cạnh $AB$ sao cho $AB = {n}AM$'
        cm_ab=Rational(n-1,n)
        cg_ab_raw=Rational(3*n-1,n)
        u1=Rational(3*n-1,3*n)
        v1=Rational(2,3)
        u2=q-Rational(r,n)
        v2=Rational(q+r,1)
        c_ab=u1*u2
        c_ad=v1*v2
        kq_b=sp.simplify((c_ab+c_ad)*L**2)
        xM=round(4.0/n,2)
        xG=round(4.0/(3*n),2)
        yG=2.67
        hinhve=(
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line join=round, line cap=round, line width=1pt]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (B) at (4,4);\n'
            '\\coordinate (A) at (0,4);\n'
            '\\coordinate (M) at (%s,4);\n'
            '\\coordinate (G) at (%s,%s);\n'
            '\\draw (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D) (D)--(M);\n'
            '\\foreach \\p/\\pos in {A/left,B/right,C/right,D/left,M/above,G/left}{\\fill (\\p) circle (1.5pt) node[\\pos] {$\\p$};}\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
            %(xM,xG,yG)
        )
        noidungcauhoi=(
            'Cho hình vuông $ABCD$ cạnh $%s$. %s, $G$ là trọng tâm tam giác $ADM$. Tính giá trị các biểu thức sau: \\\\ \n'
            'a) $\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD} + %s\\overrightarrow{BC}\\right)$. \\\\ \n'
            'b) $\\overrightarrow{CG}\\cdot\\left(%s\\overrightarrow{CA} + %s\\overrightarrow{DM}\\right)$. \n'
            %(latex(L),m_desc,p_str,q_str,r_str)
        )
        loigiai_text=(
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Theo quy tắc hình bình hành ta có $\\overrightarrow{AB} + \\overrightarrow{AD} = \\overrightarrow{AC}$.\\\\ \n'
            'Do đó $\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD} + %s\\overrightarrow{BC}\\right) = \\overrightarrow{AC}\\cdot\\overrightarrow{BD} + %s\\overrightarrow{AC}\\cdot\\overrightarrow{BC} = %s\\overrightarrow{CA}\\cdot\\overrightarrow{CB} = %s\\left|\\overrightarrow{CA}\\right|\\cdot\\left|\\overrightarrow{CB}\\right|\\cos\\widehat{ACB}$ ($\\overrightarrow{AC}\\cdot\\overrightarrow{BD} = 0$ vì $\\overrightarrow{AC} \\perp \\overrightarrow{BD}$).\\\\ \n'
            'Mặt khác $\\widehat{ACB} = 45^\\circ$ và theo định lý Pitago ta có: $AC = \\sqrt{%s + %s} = %s$.\\\\ \n'
            'Suy ra $\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD} + %s\\overrightarrow{BC}\\right) = %s%s\\cdot %s\\cos 45^\\circ = %s$.\n'
            '\\item Vì $G$ là trọng tâm tam giác $ADM$ nên $\\overrightarrow{CG} = \\dfrac{1}{3}\\left(\\overrightarrow{CD} + \\overrightarrow{CA} + \\overrightarrow{CM}\\right)$.\\\\ \n'
            'Ta có $\\overrightarrow{CD} = -\\overrightarrow{AB}$, $\\overrightarrow{CA} = -\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right)$ và $\\overrightarrow{AM} = \\dfrac{1}{%s}\\overrightarrow{AB}$.\\\\ \n'
            'Hơn nữa $\\overrightarrow{CM} = \\overrightarrow{CA} + \\overrightarrow{AM} = -\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right) + \\dfrac{1}{%s}\\overrightarrow{AB} = -\\left(%s + \\overrightarrow{AD}\\right)$.\\\\ \n'
            'Suy ra $\\overrightarrow{CG} = \\dfrac{1}{3}\\left[-\\overrightarrow{AB} - \\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right) - \\left(%s + \\overrightarrow{AD}\\right)\\right] = -\\dfrac{1}{3}\\left(%s + 2\\overrightarrow{AD}\\right) = -\\left(%s + %s\\right)$.\\\\ \n'
            'Ta lại có $%s\\overrightarrow{CA} + %s\\overrightarrow{DM} = -%s\\left(\\overrightarrow{AB} + \\overrightarrow{AD}\\right) + %s\\left(\\dfrac{1}{%s}\\overrightarrow{AB} - \\overrightarrow{AD}\\right) = -\\left(%s + %s\\right)$.\\\\ \n'
            'Vì $\\overrightarrow{AB} \\perp \\overrightarrow{AD}$ nên $\\overrightarrow{AB}\\cdot\\overrightarrow{AD} = 0$, suy ra\\\\ \n'
            '$\\overrightarrow{CG}\\cdot\\left(%s\\overrightarrow{CA} + %s\\overrightarrow{DM}\\right) = \\left(%s + %s\\right)\\left(%s + %s\\right) = %s + %s = %s$.\n'
            '\\end{enumEX}\n'
            %(p_str,p_str,p_str,p_str,L_bp,L_bp,latex(AC),p_str,p_dot,latex(L),latex(AC),latex(kq_a),n,n,hs_vec(cm_ab,'\\overrightarrow{AB}'),hs_vec(cm_ab,'\\overrightarrow{AB}'),hs_vec(cg_ab_raw,'\\overrightarrow{AB}'),hs_vec(u1,'\\overrightarrow{AB}'),hs_vec(v1,'\\overrightarrow{AD}'),q_str,r_str,q_str,r_str,n,hs_vec(u2,'\\overrightarrow{AB}'),hs_vec(v2,'\\overrightarrow{AD}'),q_str,r_str,hs_vec(u1,'\\overrightarrow{AB}'),hs_vec(v1,'\\overrightarrow{AD}'),hs_vec(u2,'\\overrightarrow{AB}'),hs_vec(v2,'\\overrightarrow{AD}'),hs_vec(c_ab,'AB^2'),hs_vec(c_ad,'AD^2'),latex(kq_b))
        )
        noidungcauhoi=chuan_dau(noidungcauhoi)
        loigiai=hinhve+chuan_dau(loigiai_text)
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
