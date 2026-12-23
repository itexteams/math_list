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


def bt_dang19_p4_b3_c1_hh12(self):
    # Random điểm A và hai vectơ khác không trực giao u = AB, v = AC có tọa độ nguyên
    nonzero = [-3, -2, -1, 1, 2, 3]
    while True:
        ux = random.choice(nonzero)
        uy = random.choice(nonzero)
        uz = random.choice(nonzero)
        vx = random.choice(nonzero)
        vy = random.choice(nonzero)
        rem = -(ux * vx + uy * vy)
        if rem != 0 and rem % uz == 0:
            vz = rem // uz
            if 1 <= abs(vz) <= 4:
                break

    xA = random.randint(-4, 4)
    yA = random.randint(-4, 4)
    zA = random.randint(-4, 4)

    xB, yB, zB = xA + ux, yA + uy, zA + uz
    xC, yC, zC = xA + vx, yA + vy, zA + vz
    xD, yD, zD = xC + ux, yC + uy, zC + uz

    u2 = ux * ux + uy * uy + uz * uz
    v2 = vx * vx + vy * vy + vz * vz
    AB_sym = sp.sqrt(u2)
    AC_sym = sp.sqrt(v2)
    area_sym = sp.simplify(AB_sym * AC_sym)

    AB_tex = latex(AB_sym)
    AC_tex = latex(AC_sym)
    area_tex = latex(area_sym)

    def fmt_sub(b_val, a_val):
        return "%s - (%s)" % (b_val, a_val) if a_val < 0 else "%s - %s" % (b_val, a_val)

    def fmt_mul(a_val, b_val):
        a_s = "(%s)" % a_val if a_val < 0 else str(a_val)
        b_s = "(%s)" % b_val if b_val < 0 else str(b_val)
        return "%s \\cdot %s" % (a_s, b_s)

    def fmt_eq_sub(c_val, u_val):
        return "%s + %s" % (u_val, c_val) if c_val >= 0 else "%s + (%s)" % (u_val, c_val)

    noidungcauhoi = (
        "Trong không gian $Oxyz$, cho ba điểm $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$.\\\\ \n"
        "a) Tính tọa độ các vectơ $\\overrightarrow{AB}$, $\\overrightarrow{AC}$ và chứng minh tam giác $ABC$ vuông tại $A$.\\\\ \n"
        "b) Tìm tọa độ điểm $D$ sao cho tứ giác $ABDC$ là hình chữ nhật và tính diện tích hình chữ nhật $ABDC$.\n"
    ) % (xA, yA, zA, xB, yB, zB, xC, yC, zC)

    loigiai = (
        "a) Ta có:\\\\ \n"
        "$\\overrightarrow{AB} = (%s; %s; %s) = (%s; %s; %s)$.\\\\ \n"
        "$\\overrightarrow{AC} = (%s; %s; %s) = (%s; %s; %s)$.\\\\ \n"
        "Xét tích vô hướng:\\\\ \n"
        "$\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = %s + %s + %s = 0$.\\\\ \n"
        "Suy ra $\\overrightarrow{AB} \\perp \\overrightarrow{AC}$ (hay $AB \\perp AC$). "
        "Vậy tam giác $ABC$ vuông tại $A$.\\\\ \n"
        "b) Gọi $D(x_D; y_D; z_D)$. Khi đó $\\overrightarrow{CD} = (%s; %s; %s)$.\\\\ \n"
        "Vì tam giác $ABC$ vuông tại $A$ nên tứ giác $ABDC$ là hình chữ nhật khi và chỉ khi "
        "$\\overrightarrow{CD} = \\overrightarrow{AB}$, tức là:\\\\ \n"
        "$\\begin{cases} %s = %s \\\\ %s = %s \\\\ %s = %s \\end{cases} "
        "\\Leftrightarrow \\begin{cases} x_D = %s = %s \\\\ y_D = %s = %s \\\\ z_D = %s = %s \\end{cases}$.\\\\ \n"
        "Vậy điểm $D$ cần tìm có tọa độ là $D(%s; %s; %s)$.\\\\ \n"
        "Ta có $AB = |\\overrightarrow{AB}| = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = %s$ và "
        "$AC = |\\overrightarrow{AC}| = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = %s$.\\\\ \n"
        "Diện tích hình chữ nhật $ABDC$ là $S_{ABDC} = AB \\cdot AC = %s \\cdot %s = %s$."
    ) % (
        fmt_sub(xB, xA), fmt_sub(yB, yA), fmt_sub(zB, zA), ux, uy, uz,
        fmt_sub(xC, xA), fmt_sub(yC, yA), fmt_sub(zC, zA), vx, vy, vz,
        fmt_mul(ux, vx), fmt_mul(uy, vy), fmt_mul(uz, vz),
        latex(sp.Symbol('x_D') - xC), latex(sp.Symbol('y_D') - yC), latex(sp.Symbol('z_D') - zC),
        latex(sp.Symbol('x_D') - xC), ux,
        latex(sp.Symbol('y_D') - yC), uy,
        latex(sp.Symbol('z_D') - zC), uz,
        fmt_eq_sub(xC, ux), xD,
        fmt_eq_sub(yC, uy), yD,
        fmt_eq_sub(zC, uz), zD,
        xD, yD, zD,
        ux, uy, uz, AB_tex,
        vx, vy, vz, AC_tex,
        AB_tex, AC_tex, area_tex,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
