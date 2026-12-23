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


def bt_dang13_p3_b2_c1_hh12(self):
    # Random điểm A, vectơ chỉ phương AB khác 0 và hệ số tỉ lệ k khác 0, 1
    xA = random.randint(-4, 4)
    yA = random.randint(-4, 4)
    zA = random.randint(-4, 4)

    nonzero = [-4, -3, -2, -1, 1, 2, 3, 4]
    ux = random.choice(nonzero)
    uy = random.choice(nonzero)
    uz = random.choice(nonzero)

    k = random.choice([-3, -2, 2, 3, 4])

    xB, yB, zB = xA + ux, yA + uy, zA + uz
    xC, yC, zC = xA + k * ux, yA + k * uy, zA + k * uz

    variant = random.choice([1, 1, 2, 3])
    if variant == 1:
        c_coord_str = "(%s; y; z)" % xC
        expr_ask = "y + z"
        var1, var2 = "y", "z"
        u_known, v1, v2 = ux, uy, uz
        c_known = xC
        a_known, a1, a2 = xA, yA, zA
        val1, val2 = yC, zC
    elif variant == 2:
        c_coord_str = "(x; %s; z)" % yC
        expr_ask = "x + z"
        var1, var2 = "x", "z"
        u_known, v1, v2 = uy, ux, uz
        c_known = yC
        a_known, a1, a2 = yA, xA, zA
        val1, val2 = xC, zC
    else:
        c_coord_str = "(x; y; %s)" % zC
        expr_ask = "x + y"
        var1, var2 = "x", "y"
        u_known, v1, v2 = uz, ux, uy
        c_known = zC
        a_known, a1, a2 = zA, xA, yA
        val1, val2 = xC, yC

    ans = val1 + val2

    sym_v1 = sp.Symbol(var1)
    sym_v2 = sp.Symbol(var2)
    ac_1_tex = latex(sym_v1 - a1)
    ac_2_tex = latex(sym_v2 - a2)
    if variant == 1:
        ac_vec_tex = "(%s; %s; %s)" % (c_known - a_known, ac_1_tex, ac_2_tex)
        ratio_tex = "\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}" % (
            c_known - a_known, ux, ac_1_tex, uy, ac_2_tex, uz
        )
    elif variant == 2:
        ac_vec_tex = "(%s; %s; %s)" % (ac_1_tex, c_known - a_known, ac_2_tex)
        ratio_tex = "\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}" % (
            ac_1_tex, ux, c_known - a_known, uy, ac_2_tex, uz
        )
    else:
        ac_vec_tex = "(%s; %s; %s)" % (ac_1_tex, ac_2_tex, c_known - a_known)
        ratio_tex = "\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}" % (
            ac_1_tex, ux, ac_2_tex, uy, c_known - a_known, uz
        )

    noidungcauhoi = (
        "Trong không gian $Oxyz$, cho ba điểm $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C%s$. "
        "Biết rằng ba điểm $A, B, C$ thẳng hàng. Giá trị của $%s$ bằng bao nhiêu?\n"
    ) % (xA, yA, zA, xB, yB, zB, c_coord_str, expr_ask)

    if val2 >= 0:
        sum_calc = "%s + %s = %s" % (val1, val2, ans)
    else:
        sum_calc = "%s + (%s) = %s" % (val1, val2, ans)

    k_mul_tex = "(%s)" % k if k < 0 else str(k)

    loigiai = (
        "Ta có $\\overrightarrow{AB} = (%s; %s; %s)$ và $\\overrightarrow{AC} = %s$.\\\\ \n"
        "Vì ba điểm $A, B, C$ thẳng hàng nên hai vectơ $\\overrightarrow{AC}$ và $\\overrightarrow{AB}$ cùng phương, suy ra:\n"
        "$$%s = %s$$"
        "Từ đó ta tìm được $%s = %s + %s \\cdot (%s) = %s$ và $%s = %s + %s \\cdot (%s) = %s$.\\\\ \n"
        "Vậy $%s = %s$."
    ) % (
        ux, uy, uz, ac_vec_tex,
        ratio_tex, k,
        var1, a1, k_mul_tex, v1, val1,
        var2, a2, k_mul_tex, v2, val2,
        expr_ask, sum_calc,
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
