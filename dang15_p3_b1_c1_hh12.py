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


def bt_dang15_p3_b1_c1_hh12(self):
    def fmt_fr_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        s = ('%s' % float(fr)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Danh sách các vectơ cạnh bên và dấu tỉ lệ so với vectơ BB'
    side_vecs = [
        ("C'C", -1, "\\overrightarrow{B'B}"),
        ("CC'", 1, "\\overrightarrow{BB'}"),
        ("B'B", -1, None),
        ("BB'", 1, None),
        ("A'A", -1, "\\overrightarrow{B'B}"),
        ("AA'", 1, "\\overrightarrow{BB'}"),
    ]
    mid_vecs = [
        ("OM", 1),
        ("MO", -1),
    ]

    # Chọn dạng đẳng thức: (1) p * vec_canh = k * vec_OM/MO, hoặc (2) q * vec_OM/MO = k * vec_canh
    mode = random.choice(['side_eq_k_mid', 'side_eq_k_mid', 'mid_eq_k_side'])
    s_name, s_sign, bridge_tex = random.choice(side_vecs)
    m_name, m_sign = random.choice(mid_vecs)

    # Trong tam giác A'BB', OM là đường trung bình => vec(OM) = 1/2 * vec(BB') <=> vec(BB') = 2 * vec(OM)
    if mode == 'side_eq_k_mid':
        p = random.choice([1, 1, 2, 3, 4])
        k_val = Fraction(2 * p * s_sign * m_sign, 1)
        lhs_tex = '%s\\overrightarrow{%s}' % ('' if p == 1 else str(p), s_name)
        eq_tex = '%s = k\\overrightarrow{%s}' % (lhs_tex, m_name)
        if bridge_tex is not None:
            eq_chain = (
                '\\overrightarrow{%s} = %s = %s\\overrightarrow{%s}'
                % (s_name, bridge_tex, 2 * s_sign * m_sign, m_name)
            )
        else:
            eq_chain = (
                '\\overrightarrow{%s} = %s\\overrightarrow{%s}'
                % (s_name, 2 * s_sign * m_sign, m_name)
            )
        if p == 1:
            final_step = 'Suy ra $%s \\Rightarrow k = %s$.' % (eq_chain, fmt_fr_vi(k_val))
        else:
            final_step = (
                'Suy ra $%s \\Rightarrow %s = %s\\overrightarrow{%s} \\Rightarrow k = %s$.'
                % (eq_chain, lhs_tex, fmt_fr_vi(k_val), m_name, fmt_fr_vi(k_val))
            )
    else:
        q = random.choice([1, 2, 4, 6])
        k_val = Fraction(q * m_sign * s_sign, 2)
        lhs_tex = '%s\\overrightarrow{%s}' % ('' if q == 1 else str(q), m_name)
        eq_tex = '%s = k\\overrightarrow{%s}' % (lhs_tex, s_name)
        om_coef_s = Fraction(m_sign * s_sign, 2)
        coef_om_tex = ('\\dfrac{1}{2}' if om_coef_s > 0 else '-\\dfrac{1}{2}')
        if bridge_tex is not None:
            eq_chain = (
                '\\overrightarrow{%s} = %s\\overrightarrow{%s} = %s\\overrightarrow{%s}'
                % (m_name, coef_om_tex, "BB'" if s_sign > 0 else "B'B", coef_om_tex, s_name)
            )
        else:
            eq_chain = (
                '\\overrightarrow{%s} = %s\\overrightarrow{%s}'
                % (m_name, coef_om_tex, s_name)
            )
        if q == 1:
            final_step = 'Suy ra $%s \\Rightarrow k = %s$.' % (eq_chain, fmt_fr_vi(k_val))
        else:
            final_step = (
                'Suy ra $%s \\Rightarrow %s = %s\\overrightarrow{%s} \\Rightarrow k = %s$.'
                % (eq_chain, lhs_tex, fmt_fr_vi(k_val), s_name, fmt_fr_vi(k_val))
            )

    ans_s = fmt_fr_vi(k_val)

    # Hình vẽ TikZ cố định tọa độ điểm, màu black, nét dày 1pt, giữ đúng 100% hình dạng trong ảnh
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (1.5,-0.8);\n'
        '\\coordinate (C) at (3.2,0);\n'
        '\\coordinate (Ap) at (0.65,2.5);\n'
        '\\coordinate (Bp) at (2.15,1.7);\n'
        '\\coordinate (Cp) at (3.85,2.5);\n'
        '\\coordinate (O) at (1.075,0.85);\n'
        '\\coordinate (M) at (1.40,2.10);\n'
        '\\draw[line width=1pt, dashed] (A)--(C);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(Cp)--(Ap)--(A);\n'
        '\\draw[line width=1pt] (Ap)--(Bp)--(Cp) (B)--(Bp);\n'
        '\\draw[line width=1pt] (A)--(Bp) (Ap)--(B) (O)--(M);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (Ap) circle (1pt) node[above left] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[below right] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[above right] {$C\'$};\n'
        '\\fill (O) circle (1pt) node[left] {$O$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lăng trụ $ABC.A\'B\'C\'$. Gọi $O$ là giao điểm của $AB\'$ và $A\'B$, $M$ là trung điểm của $A\'B\'$ (như hình vẽ). '
        'Biết $%s$, $k \\in \\mathbb{R}$. Giá trị của $k$ bằng bao nhiêu?\n'
        '%s\n'
        % (eq_tex, hinh_ve)
    )

    loigiai = (
        'Vì $ABB\'A\'$ là hình bình hành có $O$ là giao điểm hai đường chéo $AB\'$ và $A\'B$ nên $O$ là trung điểm của $A\'B$.\\\\\n'
        'Lại có $M$ là trung điểm của $A\'B\'$, suy ra $OM$ là đường trung bình của tam giác $A\'BB\'$.\\\\\n'
        'Do đó $OM // BB\'$ và $OM = \\dfrac{1}{2}BB\'$, tức là $\\overrightarrow{OM} = \\dfrac{1}{2}\\overrightarrow{BB\'}$ '
        'hay $\\overrightarrow{BB\'} = 2\\overrightarrow{OM}$.\\\\\n'
        'Mặt khác các cạnh bên của hình lăng trụ bằng nhau và cùng hướng nên $\\overrightarrow{AA\'} = \\overrightarrow{BB\'} = \\overrightarrow{CC\'}$.\\\\\n'
        '%s'
        % final_step
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_s

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
