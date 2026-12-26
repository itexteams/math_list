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


def bt_dang18_p3_b1_c1_hh12(self):
    def _lincomb_tex(coeffs, names):
        parts = []
        for c, nm in zip(coeffs, names):
            if c == 0:
                continue
            if not parts:
                parts.append(nm if c > 0 else '-%s' % nm)
            else:
                parts.append((' + %s' if c > 0 else ' - %s') % nm)
        return ''.join(parts)

    def _sum_terms_tex(prods, items):
        parts = []
        for p, it in zip(prods, items):
            if p == 0:
                continue
            if not parts:
                parts.append(it if p > 0 else '-%s' % it)
            else:
                parts.append((' + %s' if p > 0 else ' - %s') % it)
        return ''.join(parts)

    # Tọa độ các đỉnh trong cơ sở (SA, AB, AD) tính từ A
    pts_basis = {
        'A': (0, 0, 0),
        'S': (-1, 0, 0),
        'B': (0, 1, 0),
        'C': (0, 1, 1),
        'D': (0, 0, 1),
    }
    basis_vecs = ['\\overrightarrow{SA}', '\\overrightarrow{AB}', '\\overrightarrow{AD}']
    basis_lens_sq = ['SA^2', 'AB^2', 'AD^2']
    basis_vec_sq = ['\\overrightarrow{SA}^2', '\\overrightarrow{AB}^2', '\\overrightarrow{AD}^2']

    vec_pairs = [
        ('SC', 'BD'),
        ('SC', 'DB'),
        ('SB', 'SC'),
        ('SD', 'SC'),
        ('SC', 'AC'),
        ('SC', 'CA'),
        ('CS', 'AC'),
        ('BS', 'CS'),
    ]

    while True:
        ab = randint(2, 10)
        ad = randint(2, 10)
        sa = randint(3, 12)
        if ab == ad:
            continue
        u_name, v_name = random.choice(vec_pairs)
        u_c = [pts_basis[u_name[1]][k] - pts_basis[u_name[0]][k] for k in range(3)]
        v_c = [pts_basis[v_name[1]][k] - pts_basis[v_name[0]][k] for k in range(3)]
        prods = [u_c[k] * v_c[k] for k in range(3)]
        dot_val = prods[0] * (sa ** 2) + prods[1] * (ab ** 2) + prods[2] * (ad ** 2)
        if dot_val != 0 and len(str(dot_val)) <= 4:
            break

    u_tex = '\\overrightarrow{%s}' % u_name
    v_tex = '\\overrightarrow{%s}' % v_name
    u_exp = _lincomb_tex(u_c, basis_vecs)
    v_exp = _lincomb_tex(v_c, basis_vecs)

    vec_sq_tex = _sum_terms_tex(prods, basis_vec_sq)
    len_sq_tex = _sum_terms_tex(prods, basis_lens_sq)
    num_sq_tex = _sum_terms_tex(prods, ['%s^2' % sa, '%s^2' % ab, '%s^2' % ad])

    noidungcauhoi = (
        'Cho hình chóp $S.ABCD$ có đáy là hình chữ nhật có $AB = %s$, $AD = %s$, '
        'cạnh bên $SA$ vuông góc mặt phẳng $(ABCD)$ và $SA = %s$. '
        'Tích vô hướng của $%s$ và $%s$ bằng bao nhiêu?'
    ) % (ab, ad, sa, u_tex, v_tex)

    loigiai = (
        'Vì $ABCD$ là hình chữ nhật và $SA \\perp (ABCD)$ nên ba vectơ $\\overrightarrow{SA}$, '
        '$\\overrightarrow{AB}$, $\\overrightarrow{AD}$ đôi một vuông góc với nhau, suy ra:\\\\\n'
        '$\\overrightarrow{SA} \\cdot \\overrightarrow{AB} = '
        '\\overrightarrow{AB} \\cdot \\overrightarrow{AD} = '
        '\\overrightarrow{AD} \\cdot \\overrightarrow{SA} = 0$.\\\\\n'
        'Biểu diễn các vectơ theo $\\overrightarrow{SA}$, $\\overrightarrow{AB}$, $\\overrightarrow{AD}$:\\\\\n'
        '$%s = %s$; $\\quad %s = %s$.\\\\\n'
        'Khi đó tích vô hướng của $%s$ và $%s$ là:\\\\\n'
        '$%s \\cdot %s = \\left(%s\\right) \\cdot \\left(%s\\right) = %s = %s = %s = %s$.'
    ) % (
        u_tex, u_exp, v_tex, v_exp,
        u_tex, v_tex,
        u_tex, v_tex, u_exp, v_exp, vec_sq_tex, len_sq_tex, num_sq_tex, dot_val,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (dot_val)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
