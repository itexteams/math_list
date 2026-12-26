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


def bt_dang43_p1_b1_c1_hh12(self):
    pyramid_sets = [
        ('S', 'A', 'B', 'C'),
        ('S', 'M', 'N', 'P'),
        ('A', 'B', 'C', 'D'),
        ('D', 'A', 'B', 'C'),
    ]
    P, U, V, W = random.choice(pyramid_sets)
    G = random.choice(['G', 'I'])

    base_verts = [U, V, W]
    random.shuffle(base_verts)
    b0, b1, b2 = base_verts

    dang = random.choice(['1', '2', '3', '4'])
    pg = '\\overrightarrow{%s%s}' % (P, G)
    gp = '\\overrightarrow{%s%s}' % (G, P)
    gu = '\\overrightarrow{%s%s}' % (G, b0)
    gv = '\\overrightarrow{%s%s}' % (G, b1)
    gw = '\\overrightarrow{%s%s}' % (G, b2)
    pu = '\\overrightarrow{%s%s}' % (P, b0)
    pv = '\\overrightarrow{%s%s}' % (P, b1)
    pw = '\\overrightarrow{%s%s}' % (P, b2)
    up = '\\overrightarrow{%s%s}' % (b0, P)
    vp = '\\overrightarrow{%s%s}' % (b1, P)
    wp = '\\overrightarrow{%s%s}' % (b2, P)

    if dang == '1':
        bieu_thuc = '%s + %s + %s' % (pu, pv, pw)
        da_d = '\\True $3%s$' % pg
        da_s1 = '$\\vec{0}$'
        da_s2 = '$2%s$' % pg
        da_s3 = '$%s$' % pg
        loigiai = (
            'Vì $%s$ là trọng tâm tam giác $%s%s%s$ nên ta có $%s + %s + %s = \\vec{0}$.\\\\\n'
            'Áp dụng quy tắc ba điểm với điểm $%s$, ta được:\\\\\n'
            '$%s + %s + %s = \\left(%s + %s\\right) + \\left(%s + %s\\right) + \\left(%s + %s\\right) '
            '= 3%s + \\left(%s + %s + %s\\right) = 3%s$.'
        ) % (
            G, U, V, W, gu, gv, gw,
            P,
            pu, pv, pw, pg, gu, pg, gv, pg, gw,
            pg, gu, gv, gw, pg,
        )
    elif dang == '2':
        bieu_thuc = '%s + %s + %s' % (up, vp, wp)
        da_d = '\\True $3%s$' % gp
        da_s1 = '$3%s$' % pg
        da_s2 = '$\\vec{0}$'
        da_s3 = '$2%s$' % gp
        loigiai = (
            'Vì $%s$ là trọng tâm tam giác $%s%s%s$ nên ta có $%s + %s + %s = \\vec{0}$.\\\\\n'
            'Suy ra $%s + %s + %s = 3%s$.\\\\\n'
            'Do đó: $%s + %s + %s = -\\left(%s + %s + %s\\right) = -3%s = 3%s$.'
        ) % (
            G, U, V, W, gu, gv, gw,
            pu, pv, pw, pg,
            up, vp, wp, pu, pv, pw, pg, gp,
        )
    elif dang == '3':
        bieu_thuc = '%s + %s + %s - 2%s' % (pu, pv, pw, pg)
        da_d = '\\True $%s$' % pg
        da_s1 = '$\\vec{0}$'
        da_s2 = '$2%s$' % pg
        da_s3 = '$3%s$' % pg
        loigiai = (
            'Vì $%s$ là trọng tâm tam giác $%s%s%s$ nên ta có $%s + %s + %s = \\vec{0}$.\\\\\n'
            'Suy ra $%s + %s + %s = 3%s$.\\\\\n'
            'Do đó: $%s + %s + %s - 2%s = 3%s - 2%s = %s$.'
        ) % (
            G, U, V, W, gu, gv, gw,
            pu, pv, pw, pg,
            pu, pv, pw, pg, pg, pg, pg,
        )
    else:
        bieu_thuc = '%s + %s + %s + %s' % (pu, pv, pw, gp)
        da_d = '\\True $2%s$' % pg
        da_s1 = '$\\vec{0}$'
        da_s2 = '$%s$' % pg
        da_s3 = '$3%s$' % pg
        loigiai = (
            'Vì $%s$ là trọng tâm tam giác $%s%s%s$ nên ta có $%s + %s + %s = \\vec{0}$.\\\\\n'
            'Suy ra $%s + %s + %s = 3%s$.\\\\\n'
            'Do đó: $%s + %s + %s + %s = 3%s - %s = 2%s$.'
        ) % (
            G, U, V, W, gu, gv, gw,
            pu, pv, pw, pg,
            pu, pv, pw, gp, pg, pg, pg,
        )

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    noidungcauhoi = (
        'Cho hình chóp $%s.%s%s%s$ có $%s$ là trọng tâm tam giác $%s%s%s$. '
        'Vectơ $%s$ bằng\n'
    ) % (P, U, V, W, G, U, V, W, bieu_thuc)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choice \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content
