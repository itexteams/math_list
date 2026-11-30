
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


def bt_dang27_p1_b5_c2_hh10(self):
    def deg_min_str(rad):
        deg_total = math.degrees(rad)
        d = int(deg_total)
        m = int((deg_total - d) * 60)
        return '%d^\\circ %d\'' % (d, m)
    def fmt_num_sum(p1, p2):
        if p2 >= 0:
            return '%d + %d' % (p1, p2)
        return '%d - %d' % (p1, -p2)
    lisdang = ['1', '2', '3']
    dang = random.choice(lisdang)
    tri_list = [
        ('A', 'B', 'C'),
        ('M', 'N', 'P'),
        ('D', 'E', 'F')
    ]
    P1, P2, P3 = random.choice(tri_list)
    coords = [-3, -2, -1, 0, 1, 2, 3, 4]
    while True:
        x1 = random.choice(coords)
        y1 = random.choice(coords)
        x2 = random.choice(coords)
        y2 = random.choice(coords)
        x3 = random.choice(coords)
        y3 = random.choice(coords)
        if dang == '1':
            V, U, W = P1, P2, P3
            xv, yv, xu, yu, xw, yw = x1, y1, x2, y2, x3, y3
        elif dang == '2':
            V, U, W = P2, P1, P3
            xv, yv, xu, yu, xw, yw = x2, y2, x1, y1, x3, y3
        else:
            V, U, W = P3, P1, P2
            xv, yv, xu, yu, xw, yw = x3, y3, x1, y1, x2, y2
        ux, uy = xu - xv, yu - yv
        wx, wy = xw - xv, yw - yv
        s1 = ux * ux + uy * uy
        s2 = wx * wx + wy * wy
        dot = ux * wx + uy * wy
        cross = ux * wy - uy * wx
        if s1 > 1 and s2 > 1 and dot != 0 and cross != 0:
            break
    rad = math.acos(dot / math.sqrt(s1 * s2))
    ans_str = deg_min_str(rad)
    da = '$%s$' % ans_str
    supp_str = deg_min_str(math.pi - rad)
    comp_str = deg_min_str(abs(math.pi / 2 - rad))
    alt_str = deg_min_str(abs(math.pi / 2 - (math.pi - rad)))
    cand_opts = ['90^\\circ', supp_str, comp_str, alt_str, '45^\\circ', '60^\\circ', '120^\\circ']
    s = []
    for opt in cand_opts:
        if opt != ans_str:
            item = '$%s$' % opt
            if item not in s:
                s.append(item)
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    ang_name = '%s%s%s' % (U, V, W)
    vec1 = '\\overrightarrow{%s%s}' % (V, U)
    vec2 = '\\overrightarrow{%s%s}' % (V, W)
    num_expr = fmt_num_sum(ux * wx, uy * wy)
    len1_str = latex(sqrt(s1))
    len2_str = latex(sqrt(s2))
    cos_simpl = latex(Rational(dot, 1) / sqrt(s1 * s2))
    noidungcauhoi = 'Tam giác $%s%s%s$ có $%s(%d;%d)$, $%s(%d;%d)$, $%s(%d;%d)$. Góc $%s$ của tam giác $%s%s%s$ gần với giá trị nào dưới đây?' % (
        P1, P2, P3, P1, x1, y1, P2, x2, y2, P3, x3, y3, ang_name, P1, P2, P3
    )
    loigiai = 'Ta có $%s = (%d;%d)$; $%s = (%d;%d)$ nên $\\cos %s = \\frac{%s \\cdot %s}{\\left|%s\\right| \\cdot \\left|%s\\right|} = \\frac{%s}{%s \\cdot %s} = %s \\Rightarrow %s \\approx %s$.' % (
        vec1, ux, uy, vec2, wx, wy, ang_name, vec1, vec2, vec1, vec2, num_expr, len1_str, len2_str, cos_simpl, ang_name, ans_str
    )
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
