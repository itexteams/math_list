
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


def bt_dang20_p1_b5_c2_hh10(self):
    def fmt_dot(a, b, c, d):
        b_str = '(%d)' % b if b < 0 else '%d' % b
        d_str = '(%d)' % d if d < 0 else '%d' % d
        t1 = '%d \\cdot %s' % (a, b_str)
        if c >= 0:
            t2 = '+ %d \\cdot %s' % (c, d_str)
        else:
            t2 = '- %d \\cdot %s' % (-c, d_str)
        return '%s %s' % (t1, t2)
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)
    pt_pairs = [
        ('A', 'B'),
        ('M', 'N'),
        ('C', 'D'),
        ('E', 'F')
    ]
    P1, P2 = random.choice(pt_pairs)
    x1 = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    y1 = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
    x2 = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    y2 = random.choice([-10, -8, -6, -4, -2, 2, 4, 6, 8, 10])
    while (x1 == x2 and y1 == y2):
        x2 = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
    if dang == '1':
        vec1 = '\\overrightarrow{%sO}' % P1
        vec2 = '\\overrightarrow{O%s}' % P2
        ux, uy = -x1, -y1
        vx, vy = x2, y2
    elif dang == '2':
        vec1 = '\\overrightarrow{O%s}' % P1
        vec2 = '\\overrightarrow{O%s}' % P2
        ux, uy = x1, y1
        vx, vy = x2, y2
    elif dang == '3':
        vec1 = '\\overrightarrow{%sO}' % P1
        vec2 = '\\overrightarrow{%sO}' % P2
        ux, uy = -x1, -y1
        vx, vy = -x2, -y2
    else:
        vec1 = '\\overrightarrow{O%s}' % P1
        vec2 = '\\overrightarrow{%s%s}' % (P1, P2)
        ux, uy = x1, y1
        vx, vy = x2 - x1, y2 - y1
    ans = ux * vx + uy * vy
    da = '$%s \\cdot %s = %d$' % (vec1, vec2, ans)
    candidates = [
        -ans,
        x1 * x2 + y1 * y2,
        -(x1 * x2 + y1 * y2),
        x1 * y2 + y1 * x2,
        x1 * x2 - y1 * y2,
        0,
        ans + 4,
        ans - 4,
        ans + 12,
        ans - 12
    ]
    s = []
    for val in candidates:
        if val != ans:
            opt = '$%s \\cdot %s = %d$' % (vec1, vec2, val)
            if opt not in s:
                s.append(opt)
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = 'Trong mặt phẳng tọa độ $Oxy$, cho hai điểm $%s(%d;%d)$ và $%s(%d;%d)$. Tính tích vô hướng $%s \\cdot %s$.' % (
        P1, x1, y1, P2, x2, y2, vec1, vec2
    )
    dot_expr = fmt_dot(ux, vx, uy, vy)
    loigiai = 'Ta có $%s = (%d;%d)$, $%s = (%d;%d)$. Suy ra $%s \\cdot %s = %s = %d$.' % (
        vec1, ux, uy, vec2, vx, vy, vec1, vec2, dot_expr, ans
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
