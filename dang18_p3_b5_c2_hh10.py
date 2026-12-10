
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


def bt_dang18_p3_b5_c2_hh10(self):
    def fmt_ab(c1, c2, rhs):
        if c1 == 1:
            p1 = 'a'
        elif c1 == -1:
            p1 = '-a'
        else:
            p1 = '%da' % c1
        return '%s + %db = %d' % (p1, c2, rhs)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            u = randint(2, 5)
            xc = randint(-u + 1, u - 1)
            if xc == 0:
                continue
            yc = randint(2, 8)
            a_val = Rational(xc, 1)
            b_val = Rational(u * u - xc * xc, yc)
            kq_val = a_val + yc * b_val
            if -99 <= kq_val <= 999:
                break
        kq = int(kq_val)
        bcx = xc - u
        acx = xc + u
        rhs1 = u * (u - xc)
        rhs2 = u * (u + xc)
        eq1 = fmt_ab(bcx, yc, rhs1)
        eq2 = fmt_ab(acx, yc, rhs2)
        noidungcauhoi = (
            'Trong mặt phẳng tọa độ $Oxy$, cho tam giác $ABC$ có $A(%d;0)$, $B(%d;0)$ và $C(%d;%d)$. Gọi $H(a;b)$ là tọa độ trực tâm tam giác đã cho. Giá trị của $a+%db$ bằng bao nhiêu?'
        ) % (-u, u, xc, yc, yc)
        loigiai = (
            'Ta có $\\overrightarrow{AH}=(a+%d;b)$, $\\overrightarrow{BC}=(%d;%d)$, $\\overrightarrow{BH}=(a-%d;b)$, $\\overrightarrow{AC}=(%d;%d)$. \\\\ '
            'Vì $H$ là trực tâm $\\Delta ABC$ nên $\\begin{cases} AH\\perp BC \\\\ BH\\perp AC \\end{cases} \\Leftrightarrow \\begin{cases} \\overrightarrow{AH}\\cdot\\overrightarrow{BC}=0 \\\\ \\overrightarrow{BH}\\cdot\\overrightarrow{AC}=0 \\end{cases} \\Leftrightarrow \\begin{cases} %s \\\\ %s \\end{cases} \\Leftrightarrow \\begin{cases} a=%s \\\\ b=%s \\end{cases}$. \\\\ '
            '$\\Rightarrow a+%db=%d$.'
        ) % (
            u, bcx, yc, u, acx, yc,
            eq1, eq2, latex(a_val), latex(b_val),
            yc, kq
        )
        loigiai = loigiai.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content
