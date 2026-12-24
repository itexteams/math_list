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
    QApplication, QWidget, QMainWindow, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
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


def bt_dang43_p1_b2_c1_ds12(self):
    mode = random.choice(['max', 'min'])
    side = random.choice(['left', 'right'])
    winner = random.choice(['x1', 'x2'])

    x1 = randint(-4, 2)
    d1 = randint(1, 2)
    d2 = randint(1, 2)
    d3 = randint(1, 2)
    if side == 'left':
        p = x1 + d1
        xm = p + d2
        x2 = xm + d3
        mono_left, mono_right = x1, xm
    else:
        xm = x1 + d1
        p = xm + d2
        x2 = p + d3
        mono_left, mono_right = xm, x2

    if winner == 'x1':
        xa, xb = x1, x2
    else:
        xa, xb = x2, x1

    if mode == 'max':
        s_outs = ('+', '-', '+', '-')
        tab_signs = ',+,0,-,0,+,0,-,'
        sub_signs = ',-,0,+,'
        sub_vars = '+/$f(%s)$,-/$f(%s)$,+/$f(%s)$' % (x1, xm, x2)
        target_text = 'lớn nhất'
        cmp_p_xm = '>'
        cmp_diff = '>'
        ext_sym = '\\max'
        mono_word = 'nghịch biến' if side == 'left' else 'đồng biến'
    else:
        s_outs = ('-', '+', '-', '+')
        tab_signs = ',-,0,+,0,-,0,+,'
        sub_signs = ',+,0,-,'
        sub_vars = '-/$f(%s)$,+/$f(%s)$,-/$f(%s)$' % (x1, xm, x2)
        target_text = 'nhỏ nhất'
        cmp_p_xm = '<'
        cmp_diff = '<'
        ext_sym = '\\min'
        mono_word = 'đồng biến' if side == 'left' else 'nghịch biến'

    noidungcauhoi = (
        'Cho hàm số $y = f(x)$ liên tục trên $\\mathbb{R}$. Biết $f(%s) - f(%s) = f(%s) - f(%s)$ '
        'và bảng xét dấu của đạo hàm $f\'(x)$ như sau:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.0,lgt=1.5]\n'
        '{$x$/0.7,$f\'(x)$/0.7}\n'
        '{$-\\infty$,$%s$,$%s$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{%s}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Giá trị %s của hàm số $f(x)$ trên đoạn $[%s; %s]$ bằng'
    ) % (
        xa, p, xb, xm,
        x1, xm, x2,
        tab_signs,
        target_text, x1, x2
    )

    da_d = '\\True $f(%s)$' % xa
    da_s1 = '$f(%s)$' % xb
    da_s2 = '$f(%s)$' % xm
    da_s3 = '$f(%s)$' % p

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    loigiai = (
        'Ta có bảng biến thiên của hàm số $y = f(x)$ trên đoạn $[%s; %s]$ như sau:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.8,lgt=1.5]\n'
        '{$x$/0.7,$f\'(x)$/0.7,$f(x)$/2.1}\n'
        '{$%s$,$%s$,$%s$}\n'
        '\\tkzTabLine{%s}\n'
        '\\tkzTabVar{%s}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên, vì $f(x)$ %s trên $[%s; %s]$ nên $f(%s) %s f(%s) \\Rightarrow f(%s) - f(%s) %s 0$.\\\\ \n'
        'Theo giả thiết $f(%s) - f(%s) = f(%s) - f(%s) \\Leftrightarrow f(%s) - f(%s) = f(%s) - f(%s) %s 0 \\Rightarrow f(%s) %s f(%s)$.\\\\ \n'
        'Vậy $\\mathop{%s}\\limits_{[%s; %s]} f(x) = f(%s)$.'
    ) % (
        x1, x2,
        x1, xm, x2,
        sub_signs,
        sub_vars,
        mono_word, mono_left, mono_right, p, cmp_p_xm, xm, p, xm, cmp_diff,
        xa, p, xb, xm, xa, xb, p, xm, cmp_diff, xa, cmp_diff, xb,
        ext_sym, x1, x2, xa
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
