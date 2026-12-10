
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


def bt_dang14_p4_b5_c2_hh10(self):
    lisdang=['1','2']
    dang=random.choice(lisdang)
    if dang=='1':
        u=random.choice([1,2,3])
        v=u
        m=randint(1,5)
        n=randint(1,5)
        while m==1 and n==1:
            n=randint(2,5)
        s=random.choice([-1,1])
        k_min=abs(m*u-n*v)+1
        k_max=m*u+n*v-1
        k=randint(k_min,k_max)
        sign_str='+' if s==1 else '-'
        term_a='\\vec{a}' if m==1 else '%s\\vec{a}'%(m)
        term_b='\\vec{b}' if n==1 else '%s\\vec{b}'%(n)
        expr_vec='%s%s%s'%(term_a,sign_str,term_b)
        m2=m**2
        n2=n**2
        mn2=2*m*n
        k2=k**2
        term_a2='\\vec{a}^2' if m2==1 else '%s\\vec{a}^2'%(m2)
        term_b2='\\vec{b}^2' if n2==1 else '%s\\vec{b}^2'%(n2)
        term_moda2='|\\vec{a}|^2' if m2==1 else '%s|\\vec{a}|^2'%(m2)
        term_modb2='|\\vec{b}|^2' if n2==1 else '%s|\\vec{b}|^2'%(n2)
        val_a=m2*(u**2)
        val_b=n2*(v**2)
        val_ab=mn2*u*v
        rhs_pos=(val_a+val_b-k2) if s==-1 else (k2-val_a-val_b)
        cos_val=Rational(rhs_pos,val_ab)
        noidungcauhoi=('Cho các vectơ $\\vec{a}, \\vec{b}$ có độ dài bằng $%s$ và thỏa mãn điều kiện $|%s|=%s$. Tính $\\cos(\\vec{a},\\vec{b})$.\n'%(latex(u),expr_vec,latex(k)))
        loigiai=('Ta có $|%s|=%s \\Leftrightarrow (%s)^2=%s \\Leftrightarrow %s%s%s\\vec{a}\\cdot\\vec{b}+%s=%s$\\\\\n'
                 '$\\Leftrightarrow %s%s%s|\\vec{a}|\\cdot|\\vec{b}|\\cdot\\cos(\\vec{a},\\vec{b})+%s=%s \\Leftrightarrow %s%s%s\\cos(\\vec{a},\\vec{b})+%s=%s$\\\\\n'
                 '$\\Leftrightarrow %s\\cos(\\vec{a},\\vec{b})=%s \\Rightarrow \\cos(\\vec{a},\\vec{b})=%s$.\n'%(expr_vec,latex(k),expr_vec,latex(k2),term_a2,sign_str,latex(mn2),term_b2,latex(k2),term_moda2,sign_str,latex(mn2),term_modb2,latex(k2),latex(val_a),sign_str,latex(val_ab),latex(val_b),latex(k2),latex(val_ab),latex(rhs_pos),latex(cos_val)))
    if dang=='2':
        u=randint(1,4)
        v=randint(1,4)
        while v==u:
            v=randint(1,4)
        m=randint(1,5)
        n=randint(1,5)
        s=random.choice([-1,1])
        k_min=abs(m*u-n*v)+1
        k_max=m*u+n*v-1
        k=randint(k_min,k_max)
        sign_str='+' if s==1 else '-'
        term_a='\\vec{a}' if m==1 else '%s\\vec{a}'%(m)
        term_b='\\vec{b}' if n==1 else '%s\\vec{b}'%(n)
        expr_vec='%s%s%s'%(term_a,sign_str,term_b)
        m2=m**2
        n2=n**2
        mn2=2*m*n
        k2=k**2
        term_a2='\\vec{a}^2' if m2==1 else '%s\\vec{a}^2'%(m2)
        term_b2='\\vec{b}^2' if n2==1 else '%s\\vec{b}^2'%(n2)
        term_moda2='|\\vec{a}|^2' if m2==1 else '%s|\\vec{a}|^2'%(m2)
        term_modb2='|\\vec{b}|^2' if n2==1 else '%s|\\vec{b}|^2'%(n2)
        val_a=m2*(u**2)
        val_b=n2*(v**2)
        val_ab=mn2*u*v
        rhs_pos=(val_a+val_b-k2) if s==-1 else (k2-val_a-val_b)
        cos_val=Rational(rhs_pos,val_ab)
        noidungcauhoi=('Cho các vectơ $\\vec{a}, \\vec{b}$ có $|\\vec{a}|=%s$, $|\\vec{b}|=%s$ và thỏa mãn điều kiện $|%s|=%s$. Tính $\\cos(\\vec{a},\\vec{b})$.\n'%(latex(u),latex(v),expr_vec,latex(k)))
        loigiai=('Ta có $|%s|=%s \\Leftrightarrow (%s)^2=%s \\Leftrightarrow %s%s%s\\vec{a}\\cdot\\vec{b}+%s=%s$\\\\\n'
                 '$\\Leftrightarrow %s%s%s|\\vec{a}|\\cdot|\\vec{b}|\\cdot\\cos(\\vec{a},\\vec{b})+%s=%s \\Leftrightarrow %s%s%s\\cos(\\vec{a},\\vec{b})+%s=%s$\\\\\n'
                 '$\\Leftrightarrow %s\\cos(\\vec{a},\\vec{b})=%s \\Rightarrow \\cos(\\vec{a},\\vec{b})=%s$.\n'%(expr_vec,latex(k),expr_vec,latex(k2),term_a2,sign_str,latex(mn2),term_b2,latex(k2),term_moda2,sign_str,latex(mn2),term_modb2,latex(k2),latex(val_a),sign_str,latex(val_ab),latex(val_b),latex(k2),latex(val_ab),latex(rhs_pos),latex(cos_val)))
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
