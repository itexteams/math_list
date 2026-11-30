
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


def bt_dang12_p1_b5_c2_hh10(self):
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    tri_list = [
        ('A', 'B', 'C'),
        ('M', 'N', 'P'),
        ('I', 'J', 'K'),
        ('D', 'E', 'F')
    ]
    P1, P2, P3 = random.choice(tri_list)
    canh_chu = random.choice(['a', 'x'])
    k = random.choice([1, 2, 3])
    if k == 1:
        canh_str = canh_chu
        sq_str = '%s^2' % canh_chu
        half_sq = '\\frac{%s^2}{2}' % canh_chu
        sqrt3_half_sq = '\\frac{%s^2\\sqrt{3}}{2}' % canh_chu
    elif k == 2:
        canh_str = '2%s' % canh_chu
        sq_str = '4%s^2' % canh_chu
        half_sq = '2%s^2' % canh_chu
        sqrt3_half_sq = '2%s^2\\sqrt{3}' % canh_chu
    else:
        canh_str = '3%s' % canh_chu
        sq_str = '9%s^2' % canh_chu
        half_sq = '\\frac{9%s^2}{2}' % canh_chu
        sqrt3_half_sq = '\\frac{9%s^2\\sqrt{3}}{2}' % canh_chu
    if dang == '1':
        pair_opt = random.choice([
            (P1, P2, P2, P3, P2),
            (P2, P3, P3, P1, P3),
            (P3, P1, P1, P2, P1)
        ])
        A1, A2, B1, B2, goc_dinh = pair_opt
        vec1 = '\\overrightarrow{%s%s}' % (A1, A2)
        vec2 = '\\overrightarrow{%s%s}' % (B1, B2)
        seg1 = '%s%s' % (A1, A2)
        seg2 = '%s%s' % (B1, B2)
        da = '$%s \\cdot %s = -%s$' % (vec1, vec2, half_sq)
        s = [
            '$%s \\cdot %s = %s$' % (vec1, vec2, sq_str),
            '$%s \\cdot %s = %s$' % (vec1, vec2, sqrt3_half_sq),
            '$%s \\cdot %s = %s$' % (vec1, vec2, half_sq),
            '$%s \\cdot %s = -%s$' % (vec1, vec2, sqrt3_half_sq)
        ]
        loigiai = ('''Xác định được góc $\\left(%s, %s\\right)$ là góc ngoài của góc $%s$ nên $\\left(%s, %s\\right) = 120^\\circ$.\\\\
    Do đó $%s \\cdot %s = %s \\cdot %s \\cdot \\cos\\left(%s, %s\\right) = %s \\cdot %s \\cdot \\cos 120^\\circ = -%s$.'''
                   % (vec1, vec2, goc_dinh, vec1, vec2, vec1, vec2, seg1, seg2, vec1, vec2, canh_str, canh_str, half_sq))
    else:
        pair_opt = random.choice([
            (P2, P1, P2, P3, P2),
            (P3, P1, P3, P2, P3),
            (P1, P2, P1, P3, P1)
        ])
        A1, A2, B1, B2, goc_dinh = pair_opt
        vec1 = '\\overrightarrow{%s%s}' % (A1, A2)
        vec2 = '\\overrightarrow{%s%s}' % (B1, B2)
        seg1 = '%s%s' % (A1, A2)
        seg2 = '%s%s' % (B1, B2)
        da = '$%s \\cdot %s = %s$' % (vec1, vec2, half_sq)
        s = [
            '$%s \\cdot %s = %s$' % (vec1, vec2, sq_str),
            '$%s \\cdot %s = %s$' % (vec1, vec2, sqrt3_half_sq),
            '$%s \\cdot %s = -%s$' % (vec1, vec2, half_sq),
            '$%s \\cdot %s = -%s$' % (vec1, vec2, sqrt3_half_sq)
        ]
        loigiai = ('''Xác định được góc $\\left(%s, %s\\right)$ là góc $%s$ của tam giác đều $%s%s%s$ nên $\\left(%s, %s\\right) = 60^\\circ$.\\\\
    Do đó $%s \\cdot %s = %s \\cdot %s \\cdot \\cos\\left(%s, %s\\right) = %s \\cdot %s \\cdot \\cos 60^\\circ = %s$.'''
                   % (vec1, vec2, goc_dinh, P1, P2, P3, vec1, vec2, vec1, vec2, seg1, seg2, vec1, vec2, canh_str, canh_str, half_sq))
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = ('''Cho tam giác đều $%s%s%s$ có cạnh bằng $%s$. Tính tích vô hướng $%s \\cdot %s$.'''
                     % (P1, P2, P3, canh_str, vec1, vec2))
    da_d = ('\\True ' + str(da))
    da_s1 = str(das1)
    da_s2 = str(das2)
    da_s3 = str(das3)
    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+ 
        '\\choice \n'
        '{'+str(list_1[1])+'}\n'
        '{'+str(list_1[2])+'}\n'
        '{'+str(list_1[3])+'}\n'
        '{'+str(list_1[0])+'}\n'
        '\\loigiai{'+str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content
