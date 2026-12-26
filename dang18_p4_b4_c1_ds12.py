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


def bt_dang18_p4_b4_c1_ds12(self):
    while True:
        a_lead = random.choice([-2, -1, -1, 1, 1, 2])
        x1 = randint(-4, 2)
        x2 = randint(x1 + 1, 5)
        if x1 == 0 or x2 == 0 or x1 + x2 == 0:
            continue
        if (a_lead * (x1 + x2)) % 2 != 0:
            continue
        d_const = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])

        b_coef = -3 * a_lead * (x1 + x2) // 2
        c_coef = 3 * a_lead * x1 * x2

        poly = a_lead * x**3 + b_coef * x**2 + c_coef * x + d_const
        dpoly = sp.diff(poly, x)
        y1 = int(poly.subs(x, x1))
        y2 = int(poly.subs(x, x2))
        if abs(y1) <= 35 and abs(y2) <= 35:
            break

    poly_tex = sp.latex(poly)
    dpoly_tex = sp.latex(dpoly)

    if a_lead > 0:
        tab_line = '\\tkzTabLine{,+,0,-,0,+,}'
        tab_var = '\\tkzTabVar{-/$-\\infty$,+/$%s$,-/$%s$,+/$+\\infty$}' % (y1, y2)
        kl = (
            'Từ bảng biến thiên suy ra hàm số đạt cực đại tại $x = %s$, giá trị cực đại $y_{\\text{CĐ}} = %s$ '
            'và đạt cực tiểu tại $x = %s$, giá trị cực tiểu $y_{\\text{CT}} = %s$.\\\\\n'
            'Vậy điểm cực đại của đồ thị hàm số là $(%s; %s)$ và điểm cực tiểu của đồ thị hàm số là $(%s; %s)$.'
        ) % (x1, y1, x2, y2, x1, y1, x2, y2)
    else:
        tab_line = '\\tkzTabLine{,-,0,+,0,-,}'
        tab_var = '\\tkzTabVar{+/$+\\infty$,-/$%s$,+/$%s$,-/$-\\infty$}' % (y1, y2)
        kl = (
            'Từ bảng biến thiên suy ra hàm số đạt cực đại tại $x = %s$, giá trị cực đại $y_{\\text{CĐ}} = %s$ '
            'và đạt cực tiểu tại $x = %s$, giá trị cực tiểu $y_{\\text{CT}} = %s$.\\\\\n'
            'Vậy điểm cực đại của đồ thị hàm số là $(%s; %s)$ và điểm cực tiểu của đồ thị hàm số là $(%s; %s)$.'
        ) % (x2, y2, x1, y1, x2, y2, x1, y1)

    noidungcauhoi = 'Tìm điểm cực đại và điểm cực tiểu của đồ thị hàm số $y = %s$.\n' % (poly_tex)

    loigiai = (
        'Tập xác định: $D = \\mathbb{R}$.\\\\\n'
        'Ta có đạo hàm: $y\' = %s$.\\\\\n'
        'Cho $y\' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow x = %s$ hoặc $x = %s$.\\\\\n'
        'Thay vào hàm số ta được $y(%s) = %s$ và $y(%s) = %s$.\\\\\n'
        'Bảng biến thiên:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=2.5,lgt=1.5]\n'
        '{$x$/0.7,$y\'$/0.7,$y$/2.1}\n'
        '{$-\\infty$,$%s$,$%s$,$+\\infty$}\n'
        '%s\n'
        '%s\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        '%s'
    ) % (
        dpoly_tex,
        dpoly_tex, x1, x2,
        x1, y1, x2, y2,
        x1, x2,
        tab_line, tab_var,
        kl,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
