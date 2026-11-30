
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


def bt_dang23_p1_b5_c2_hh10(self):
    def fmt_dot(a, b, c, d):
        b_str = '(%d)' % b if b < 0 else '%d' % b
        d_str = '(%d)' % d if d < 0 else '%d' % d
        t1 = '%d \\cdot %s' % (a, b_str)
        if c >= 0:
            t2 = '+ %d \\cdot %s' % (c, d_str)
        else:
            t2 = '- %d \\cdot %s' % (-c, d_str)
        return '%s %s' % (t1, t2)
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    vec_triples = [
        ('\\vec{a}', '\\vec{b}', '\\vec{c}'),
        ('\\vec{u}', '\\vec{v}', '\\vec{w}')
    ]
    v1, v2, v3 = random.choice(vec_triples)
    nums = [-4, -3, -2, -1, 1, 2, 3, 4, 5]
    x1 = random.choice(nums)
    y1 = random.choice(nums)
    x2 = random.choice(nums)
    y2 = random.choice(nums)
    x3 = random.choice(nums)
    y3 = random.choice(nums)
    if dang == '1':
        op = '+'
        sx = x2 + x3
        sy = y2 + y3
        while sx == 0 and sy == 0:
            x3 = random.choice(nums)
            sx = x2 + x3
    else:
        op = '-'
        sx = x2 - x3
        sy = y2 - y3
        while sx == 0 and sy == 0:
            x3 = random.choice(nums)
            sx = x2 - x3
    ans = x1 * sx + y1 * sy
    da = '$P = %d$' % ans
    candidates = [
        0,
        -ans,
        x1 * sx - y1 * sy,
        x1 * sy + y1 * sx,
        x1 * (x2 - x3) + y1 * (y2 - y3) if dang == '1' else x1 * (x2 + x3) + y1 * (y2 + y3),
        ans + 2,
        ans - 2,
        ans + 10,
        ans - 10
    ]
    s = []
    for val in candidates:
        if val != ans:
            opt = '$P = %d$' % val
            if opt not in s:
                s.append(opt)
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    expr_p = 'P = %s \\cdot \\left(%s %s %s\\right)' % (v1, v2, op, v3)
    noidungcauhoi = 'Trong mặt phẳng tọa độ $Oxy$, cho ba vectơ $%s = (%d;%d)$, $%s = (%d;%d)$ và $%s = (%d;%d)$. Tính $%s$.' % (
        v1, x1, y1, v2, x2, y2, v3, x3, y3, expr_p
    )
    loigiai = 'Ta có $%s %s %s = (%d;%d)$, suy ra $%s = %s = %d$.' % (
        v2, op, v3, sx, sy, expr_p, fmt_dot(x1, sx, y1, sy), ans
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
