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


def bt_dang58_p1_b3_c1_hh12(self):
    def fmt_sq(v):
        if v < 0:
            return '(%s)^2' % v
        return '%s^2' % v

    def fmt_m_sub(z_val):
        if z_val == 0:
            return 'm^2'
        if z_val > 0:
            return '(m - %s)^2' % z_val
        return '(m + %s)^2' % abs(z_val)

    def fmt_pt(pt):
        return '(%s; %s; %s)' % (pt[0], pt[1], pt[2])

    while True:
        xA = randint(-12, 12)
        yA = randint(-8, 8)
        zA = randint(-10, 10)
        xB = randint(-12, 12)
        yB = randint(-8, 8)
        zB = randint(-10, 12)

        if (xA, yA, zA) == (xB, yB, zB):
            continue
        if zA == zB:
            continue

        coef_m = 2 * (zB - zA)
        SA = xA ** 2 + yA ** 2 + zA ** 2
        SB = xB ** 2 + yB ** 2 + zB ** 2
        rhs = SB - SA
        if rhs % coef_m != 0:
            continue
        m_val = rhs // coef_m
        if m_val == 0 or not (-10 <= m_val <= 10):
            continue

        m2_cands = [m_val - 1, m_val + 1, m_val - 2, m_val + 2]
        m2_valid = [v for v in m2_cands if v != 0 and v != m_val and v != -m_val]
        if not m2_valid:
            continue
        m_err = random.choice(m2_valid)
        wrong_axis = random.choice([(m_val, 0, 0), (0, m_val, 0)])

        p_d = (0, 0, m_val)
        p_s1 = (0, 0, -m_val)
        p_s2 = (0, 0, m_err)
        p_s3 = wrong_axis
        if len({p_d, p_s1, p_s2, p_s3}) == 4:
            break

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho hai điểm $A%s$ và $B%s$. '
        'Tìm tọa độ điểm $M$ trên trục $Oz$ sao cho $M$ cách đều hai điểm $A$ và $B$.'
    ) % (fmt_pt((xA, yA, zA)), fmt_pt((xB, yB, zB)))

    da_d = '\\True $M%s$' % fmt_pt(p_d)
    da_s1 = '$M%s$' % fmt_pt(p_s1)
    da_s2 = '$M%s$' % fmt_pt(p_s2)
    da_s3 = '$M%s$' % fmt_pt(p_s3)

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    loigiai = (
        'Vì $M$ thuộc trục $Oz$ nên gọi $M(0; 0; m)$.\\\\ \n'
        'Theo giả thiết $M$ cách đều hai điểm $A$ và $B$ nên $MA = MB \\Leftrightarrow MA^2 = MB^2$.\\\\ \n'
        'Ta có:\\\\ \n'
        '$%s + %s + %s = %s + %s + %s$\\\\ \n'
        '$\\Leftrightarrow %s m = %s \\Leftrightarrow m = %s$.\\\\ \n'
        'Vậy $M%s$.'
    ) % (
        fmt_sq(-xA), fmt_sq(-yA), fmt_m_sub(zA),
        fmt_sq(-xB), fmt_sq(-yB), fmt_m_sub(zB),
        coef_m, rhs, m_val,
        fmt_pt(p_d)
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
