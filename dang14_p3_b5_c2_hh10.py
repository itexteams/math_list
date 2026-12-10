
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


def bt_dang14_p3_b5_c2_hh10(self):
    def fmt_shift(var, val):
        if val == 0:
            return var
        elif val > 0:
            return '%s - %d' % (var, val)
        else:
            return '%s + %d' % (var, -val)
    def fmt_lin(c1, s1, c2, s2):
        if c1 == 1:
            p1 = '(%s)' % s1
        elif c1 == -1:
            p1 = '-(%s)' % s1
        else:
            p1 = '%d(%s)' % (c1, s1)
        if c2 == 1:
            p2 = '+ (%s)' % s2
        elif c2 == -1:
            p2 = '- (%s)' % s2
        elif c2 > 0:
            p2 = '+ %d(%s)' % (c2, s2)
        else:
            p2 = '- %d(%s)' % (-c2, s2)
        return '%s %s = 0' % (p1, p2)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        xh, yh = symbols('x_H y_H')
        while True:
            xa, ya = randint(-4, 4), randint(-4, 4)
            xb, yb = randint(-4, 4), randint(-4, 4)
            xi, yi = randint(-3, 3), randint(-3, 3)
            xc, yc = 3 * xi - xa - xb, 3 * yi - ya - yb
            bcx, bcy = xc - xb, yc - yb
            acx, acy = xc - xa, yc - ya
            det = (xb - xa) * acy - (yb - ya) * acx
            if det == 0 or bcx == 0 or bcy == 0 or acx == 0 or acy == 0:
                continue
            sol = sp.solve([bcx * (xh - xa) + bcy * (yh - ya), acx * (xh - xb) + acy * (yh - yb)], (xh, yh))
            a_val = sol[xh]
            b_val = sol[yh]
            n = randint(2, 4)
            s_val = a_val + n * b_val
            number = Decimal(str(float(s_val)))
            kq_dec = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            kq = str(kq_dec).replace('.', ',')
            if kq.endswith(',00'):
                kq = kq[:-3]
            elif kq.endswith('0') and ',' in kq:
                kq = kq[:-1]
            if len(kq) <= 4:
                break
        hinh_tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line width=1pt, scale=1]\n'
            '\\coordinate (A) at (1.5,3);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at (1.5,0);\n'
            '\\coordinate (E) at (2.238,2.115);\n'
            '\\coordinate (H) at (1.5,1.417);\n'
            '\\draw (A) -- (B) -- (C) -- cycle;\n'
            '\\draw (A) -- (D);\n'
            '\\draw (B) -- (E);\n'
            '\\fill (A) circle (1.5pt) node[above] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[left] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[right] {$C$};\n'
            '\\fill (D) circle (1.5pt);\n'
            '\\fill (E) circle (1.5pt);\n'
            '\\fill (H) circle (1.5pt) node[left] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        )
        noidungcauhoi = (
            'Trong mặt phẳng tọa độ $Oxy$ cho tam giác $ABC$. Biết $A(%d;%d)$, $B(%d;%d)$ và $I(%d;%d)$ là trọng tâm tam giác $ABC$. Trực tâm $H$ của tam giác $ABC$ có tọa độ $(a;b)$. Giá trị của $a+%db$ bằng bao nhiêu? (kết quả làm tròn đến hàng phần trăm).'
        ) % (xa, ya, xb, yb, xi, yi, n)
        s_ahx = fmt_shift('x_H', xa)
        s_ahy = fmt_shift('y_H', ya)
        s_bhx = fmt_shift('x_H', xb)
        s_bhy = fmt_shift('y_H', yb)
        eq1_str = fmt_lin(bcx, s_ahx, bcy, s_ahy)
        eq2_str = fmt_lin(acx, s_bhx, acy, s_bhy)
        loigiai_text = (
            'Giả sử $C(x_C;y_C)$ và $H(x_H;y_H)$. Vì $I$ là trọng tâm tam giác $ABC$ nên ta có: \\\\ '
            '$\\begin{cases} \\dfrac{x_A+x_B+x_C}{3}=x_I \\\\ \\dfrac{y_A+y_B+y_C}{3}=y_I \\end{cases} \\Rightarrow \\begin{cases} x_C=%d \\\\ y_C=%d \\end{cases} \\Rightarrow C(%d;%d)$. \\\\ '
            'Ta có: $\\overrightarrow{AH}=(%s;%s)$, $\\overrightarrow{BC}=(%d;%d)$ và $\\overrightarrow{BH}=(%s;%s)$, $\\overrightarrow{AC}=(%d;%d)$. \\\\ '
            'Do $H$ là trực tâm tam giác $ABC$ nên \\\\ '
            '$\\begin{cases} \\overrightarrow{AH}\\cdot\\overrightarrow{BC}=0 \\\\ \\overrightarrow{BH}\\cdot\\overrightarrow{AC}=0 \\end{cases} \\Leftrightarrow \\begin{cases} %s \\\\ %s \\end{cases} \\Leftrightarrow \\begin{cases} x_H=%s \\\\ y_H=%s \\end{cases} \\Rightarrow a=%s; b=%s$. \\\\ '
            'Suy ra $a+%db=%s \\approx %s$.'
        ) % (
            xc, yc, xc, yc,
            s_ahx, s_ahy, bcx, bcy, s_bhx, s_bhy, acx, acy,
            eq1_str, eq2_str, latex(a_val), latex(b_val), latex(a_val), latex(b_val),
            n, latex(s_val), kq
        )
        loigiai_text = loigiai_text.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        loigiai = hinh_tikz + loigiai_text
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content
