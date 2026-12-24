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


def bt_dang33_p3_b3_c1_hh12(self):
    def _wrap_neg(val_str, is_num=True):
        if is_num and int(val_str) < 0:
            return '(%s)' % val_str
        return str(val_str)

    def _lin_a(coef_a):
        if coef_a == 1:
            return 'a'
        if coef_a == -1:
            return '-a'
        return '%sa' % coef_a

    pos = random.choice([0, 1, 2])
    nonzero_u_choices = [-4, -3, -2, -1, 1, 2, 3, 4]

    while True:
        u = [
            random.choice(nonzero_u_choices) if i == pos else randint(-6, 6)
            for i in range(3)
        ]
        # Đảm bảo vectơ u không chỉ có đúng 1 thành phần khác 0 tại pos
        if sum(1 for val in u if val != 0) < 2:
            continue

        a_ans = random.choice([x for x in range(-20, 21) if x != 0])
        v = [randint(-8, 8) for _ in range(3)]
        v[pos] = None

        known_sum = sum(u[i] * v[i] for i in range(3) if i != pos)
        if known_sum == -u[pos] * a_ans:
            if any(v[i] != 0 for i in range(3) if i != pos):
                break

    v_disp = [a_ans if i == pos else v[i] for i in range(3)]
    v_tex_comps = ['a' if i == pos else str(v[i]) for i in range(3)]

    dot_terms = []
    for i in range(3):
        left = _wrap_neg(str(u[i]), is_num=True) if i > 0 or u[i] < 0 else str(u[i])
        right = 'a' if i == pos else _wrap_neg(str(v[i]), is_num=True)
        dot_terms.append('%s \\cdot %s' % (left, right))
    dot_expr_tex = ' + '.join(dot_terms)

    coef_a = u[pos]
    const_val = known_sum
    const_sign = '+' if const_val > 0 else '-'
    simp_eq_tex = '%s %s %s = 0' % (_lin_a(coef_a), const_sign, abs(const_val))

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho hai vectơ '
        '$\\vec{u} = (%s; %s; %s)$ và $\\vec{v} = (%s; %s; %s)$. '
        'Tìm $a$ để $\\vec{u}$ vuông góc với $\\vec{v}$.'
    ) % (u[0], u[1], u[2], v_tex_comps[0], v_tex_comps[1], v_tex_comps[2])

    loigiai = (
        'Ta có $\\vec{u}$ vuông góc với $\\vec{v}$ khi và chỉ khi '
        '$\\vec{u} \\cdot \\vec{v} = 0$\\\\\n'
        '$\\Leftrightarrow %s = 0$\\\\\n'
        '$\\Leftrightarrow %s \\Leftrightarrow a = %s$.\\\\\n'
        'Vậy $a = %s$.'
    ) % (dot_expr_tex, simp_eq_tex, a_ans, a_ans)

    dapan = ' \\shortans[0]{$%s$} ' % (a_ans)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
