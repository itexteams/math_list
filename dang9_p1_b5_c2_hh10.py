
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


def bt_dang9_p1_b5_c2_hh10(self):
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)
    vec_pairs = [
        ('\\vec{a}', '\\vec{b}'),
        ('\\vec{u}', '\\vec{v}'),
        ('\\vec{x}', '\\vec{y}'),
        ('\\vec{m}', '\\vec{n}')
    ]
    v1, v2 = random.choice(vec_pairs)
    if dang == '1':
        huong = 'cùng hướng'
        goc = '0^\\circ'
        cos_val = '1'
        da = '$%s \\cdot %s = \\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2)
        s = [
            '$%s \\cdot %s = 0$' % (v1, v2),
            '$%s \\cdot %s = -1$' % (v1, v2),
            '$%s \\cdot %s = -\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = 1$' % (v1, v2)
        ]
        loigiai = ('''Do $%s$ và $%s$ là hai vectơ %s nên $\\left(%s, %s\\right) = %s \\Rightarrow \\cos\\left(%s, %s\\right) = %s$.\\\\
    Vậy $%s \\cdot %s = \\left|%s\\right| \\cdot \\left|%s\\right|$.'''
                   % (v1, v2, huong, v1, v2, goc, v1, v2, cos_val, v1, v2, v1, v2))
    elif dang == '2':
        huong = 'ngược hướng'
        goc = '180^\\circ'
        cos_val = '-1'
        da = '$%s \\cdot %s = -\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2)
        s = [
            '$%s \\cdot %s = 0$' % (v1, v2),
            '$%s \\cdot %s = -1$' % (v1, v2),
            '$%s \\cdot %s = \\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = 1$' % (v1, v2)
        ]
        loigiai = ('''Do $%s$ và $%s$ là hai vectơ %s nên $\\left(%s, %s\\right) = %s \\Rightarrow \\cos\\left(%s, %s\\right) = %s$.\\\\
    Vậy $%s \\cdot %s = -\\left|%s\\right| \\cdot \\left|%s\\right|$.'''
                   % (v1, v2, huong, v1, v2, goc, v1, v2, cos_val, v1, v2, v1, v2))
    elif dang == '3':
        huong = 'vuông góc với nhau'
        goc = '90^\\circ'
        cos_val = '0'
        da = '$%s \\cdot %s = 0$' % (v1, v2)
        s = [
            '$%s \\cdot %s = \\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = -1$' % (v1, v2),
            '$%s \\cdot %s = -\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = 1$' % (v1, v2)
        ]
        loigiai = ('''Do $%s$ và $%s$ là hai vectơ %s nên $\\left(%s, %s\\right) = %s \\Rightarrow \\cos\\left(%s, %s\\right) = %s$.\\\\
    Vậy $%s \\cdot %s = 0$.'''
                   % (v1, v2, huong, v1, v2, goc, v1, v2, cos_val, v1, v2))
    else:
        huong = 'tạo với nhau một góc $60^\\circ$'
        goc = '60^\\circ'
        cos_val = '\\frac{1}{2}'
        da = '$%s \\cdot %s = \\frac{1}{2}\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2)
        s = [
            '$%s \\cdot %s = \\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = -\\frac{1}{2}\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = \\frac{\\sqrt{3}}{2}\\left|%s\\right| \\cdot \\left|%s\\right|$' % (v1, v2, v1, v2),
            '$%s \\cdot %s = 0$' % (v1, v2)
        ]
        loigiai = ('''Do $%s$ và $%s$ là hai vectơ %s nên $\\left(%s, %s\\right) = %s \\Rightarrow \\cos\\left(%s, %s\\right) = %s$.\\\\
    Vậy $%s \\cdot %s = \\frac{1}{2}\\left|%s\\right| \\cdot \\left|%s\\right|$.'''
                   % (v1, v2, huong, v1, v2, goc, v1, v2, cos_val, v1, v2, v1, v2))
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = ('''Cho $%s$ và $%s$ là hai vectơ %s và đều khác vectơ $\\vec{0}$. Mệnh đề nào sau đây đúng?'''
                     % (v1, v2, huong))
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
