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


def bt_dang9_p4_b2_c1_hh12(self):
    def fmt_sub_var(val, var_name):
        if val == 0:
            return '-%s' % var_name
        return '%s - %s' % (val, var_name)

    while True:
        xA, yA, zA = randint(-6, 6), randint(-6, 6), randint(-6, 6)
        xB, yB, zB = randint(-6, 6), randint(-6, 6), randint(-6, 6)
        xC, yC, zC = randint(-6, 6), randint(-6, 6), randint(-6, 6)

        vx, vy, vz = xB - xA, yB - yA, zB - zA
        ux, uy, uz = xC - xA, yC - yA, zC - zA

        # Kiểm tra ba điểm A, B, C không thẳng hàng
        cx = vy * uz - vz * uy
        cy = vz * ux - vx * uz
        cz = vx * uy - vy * ux
        if cx == 0 and cy == 0 and cz == 0:
            continue

        xD = xC - vx
        yD = yC - vy
        zD = zC - vz
        if -12 <= xD <= 12 and -12 <= yD <= 12 and -12 <= zD <= 12:
            break

    dc_x = fmt_sub_var(xC, 'x')
    dc_y = fmt_sub_var(yC, 'y')
    dc_z = fmt_sub_var(zC, 'z')

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho ba điểm không thẳng hàng $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$. '
        'Tìm tọa độ điểm $D$ sao cho tứ giác $ABCD$ là hình bình hành.'
    ) % (xA, yA, zA, xB, yB, zB, xC, yC, zC)

    loigiai = (
        'Gọi $D(x; y; z)$.\\\\ \n'
        'Ta có $\\overrightarrow{AB} = (%s; %s; %s)$, $\\overrightarrow{DC} = (%s; %s; %s)$.\\\\ \n'
        'Tứ giác $ABCD$ là hình bình hành khi $\\overrightarrow{AB} = \\overrightarrow{DC}$, suy ra '
        '$\\begin{cases} %s = %s \\\\ %s = %s \\\\ %s = %s \\end{cases}$.\\\\ \n'
        'Giải hệ ta được $x = %s$, $y = %s$, $z = %s$.\\\\ \n'
        'Vậy $D(%s; %s; %s)$.'
    ) % (
        vx, vy, vz,
        dc_x, dc_y, dc_z,
        dc_x, vx,
        dc_y, vy,
        dc_z, vz,
        xD, yD, zD,
        xD, yD, zD
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
