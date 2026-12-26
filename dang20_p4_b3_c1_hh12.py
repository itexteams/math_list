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


def bt_dang20_p4_b3_c1_hh12(self):
    def _wrap_neg(val):
        return '(%s)' % val if val < 0 else str(val)

    def _pt_tex(pt):
        return '(%s; %s; %s)' % (pt[0], pt[1], pt[2])

    # Các cặp vectơ (u, v) cho góc đặc biệt chính xác (30, 45, 60, 120, 135, 150 độ)
    base_pool = [
        ((-2, -4, 2), (0, -2, 2), 30),
        ((-2, 2, 4), (0, 3, 3), 30),
        ((2, 2, 1), (1, 4, -1), 45),
        ((2, 2, 1), (4, 5, -3), 45),
        ((-1, -2, -3), (2, -3, -1), 60),
        ((-2, -4, 2), (1, -1, 2), 60),
        ((-2, 2, 4), (2, 4, 2), 60),
        ((-1, -2, -3), (3, -1, 2), 120),
        ((-2, -4, 2), (4, 2, 2), 120),
        ((-2, -4, 2), (2, 1, 1), 120),
        ((2, 2, 1), (-4, -5, 3), 135),
        ((2, 2, 1), (-1, -4, 1), 135),
        ((-2, -2, 1), (2, 0, -2), 135),
        ((-2, -4, 2), (4, 4, 0), 150),
        ((-2, 2, 4), (3, 0, -3), 150),
    ]

    u0, v0, ang_deg = random.choice(base_pool)
    perm = [0, 1, 2]
    random.shuffle(perm)
    signs = [random.choice([-1, 1]) for _ in range(3)]

    u = [signs[k] * u0[perm[k]] for k in range(3)]
    v = [signs[k] * v0[perm[k]] for k in range(3)]
    if random.choice([True, False]):
        u, v = v, u

    pt_a = [randint(-3, 3) for _ in range(3)]
    pt_b = [pt_a[k] + u[k] for k in range(3)]
    pt_c = [pt_a[k] + v[k] for k in range(3)]

    ab_sq = sum(c * c for c in u)
    ac_sq = sum(c * c for c in v)
    dot_uv = sum(u[k] * v[k] for k in range(3))

    ab_sym = sp.sqrt(ab_sq)
    ac_sym = sp.sqrt(ac_sq)
    cos_sym = sp.simplify(sp.Integer(dot_uv) / (ab_sym * ac_sym))
    sin_sym = sp.simplify(sp.sin(sp.rad(ang_deg)))
    area_sym = sp.simplify(sp.Rational(1, 2) * ab_sym * ac_sym * sin_sym)

    ab_tex = sp.latex(ab_sym)
    ac_tex = sp.latex(ac_sym)
    cos_tex = sp.latex(cos_sym)
    sin_tex = sp.latex(sin_sym)
    area_tex = sp.latex(area_sym)

    ab_sq_sum = '%s^2 + %s^2 + %s^2' % (_wrap_neg(u[0]), _wrap_neg(u[1]), _wrap_neg(u[2]))
    ac_sq_sum = '%s^2 + %s^2 + %s^2' % (_wrap_neg(v[0]), _wrap_neg(v[1]), _wrap_neg(v[2]))
    dot_sum = '%s \\cdot %s + %s \\cdot %s + %s \\cdot %s' % (
        _wrap_neg(u[0]), _wrap_neg(v[0]),
        _wrap_neg(u[1]), _wrap_neg(v[1]),
        _wrap_neg(u[2]), _wrap_neg(v[2]),
    )

    noidungcauhoi = (
        'Trong không gian với hệ tọa độ $Oxyz$, cho tam giác $ABC$ có tọa độ các đỉnh là '
        '$A%s$, $B%s$ và $C%s$. Tính số đo $\\widehat{BAC}$ và diện tích tam giác $ABC$.\n'
    ) % (_pt_tex(pt_a), _pt_tex(pt_b), _pt_tex(pt_c))

    loigiai = (
        'Ta có $\\overrightarrow{AB} = %s$ và $\\overrightarrow{AC} = %s$.\\\\\n'
        'Độ dài các cạnh:\\\\\n'
        '$AB = \\left|\\overrightarrow{AB}\\right| = \\sqrt{%s} = %s$;\\\\\n'
        '$AC = \\left|\\overrightarrow{AC}\\right| = \\sqrt{%s} = %s$.\\\\\n'
        'Tích vô hướng:\\\\\n'
        '$\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = %s = %s$.\\\\\n'
        'Suy ra $\\cos \\widehat{BAC} = \\cos\\left(\\overrightarrow{AB}, \\overrightarrow{AC}\\right) = '
        '\\dfrac{\\overrightarrow{AB} \\cdot \\overrightarrow{AC}}{AB \\cdot AC} = '
        '\\dfrac{%s}{%s \\cdot %s} = %s \\Rightarrow \\widehat{BAC} = %s^\\circ$.\\\\\n'
        'Diện tích tam giác $ABC$ là:\\\\\n'
        '$S_{\\triangle ABC} = \\dfrac{1}{2} \\cdot AB \\cdot AC \\cdot \\sin \\widehat{BAC} = '
        '\\dfrac{1}{2} \\cdot %s \\cdot %s \\cdot %s = %s$.\\\\\n'
        'Vậy $\\widehat{BAC} = %s^\\circ$ và $S_{\\triangle ABC} = %s$.'
    ) % (
        _pt_tex(u), _pt_tex(v),
        ab_sq_sum, ab_tex,
        ac_sq_sum, ac_tex,
        dot_sum, dot_uv,
        dot_uv, ab_tex, ac_tex, cos_tex, ang_deg,
        ab_tex, ac_tex, sin_tex, area_tex,
        ang_deg, area_tex,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
