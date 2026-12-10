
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


def bt_dang22_p3_b5_c2_hh10(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ds_huong = [
            ('từ hướng đông sang hướng tây', 'từ hướng đông bắc sang hướng tây nam', 45),
            ('từ hướng đông sang hướng tây', 'từ hướng đông nam sang hướng tây bắc', 45),
            ('từ hướng tây sang hướng đông', 'từ hướng tây bắc sang hướng đông nam', 45),
            ('từ hướng tây sang hướng đông', 'từ hướng tây nam sang hướng đông bắc', 45),
            ('từ hướng bắc sang hướng nam', 'từ hướng đông bắc sang hướng tây nam', 45),
            ('từ hướng bắc sang hướng nam', 'từ hướng tây bắc sang hướng đông nam', 45),
            ('từ hướng nam sang hướng bắc', 'từ hướng đông nam sang hướng tây bắc', 45),
            ('từ hướng nam sang hướng bắc', 'từ hướng tây nam sang hướng đông bắc', 45),
            ('từ hướng đông sang hướng tây', 'từ hướng tây bắc sang hướng đông nam', 135),
            ('từ hướng đông sang hướng tây', 'từ hướng tây nam sang hướng đông bắc', 135),
            ('từ hướng tây sang hướng đông', 'từ hướng đông bắc sang hướng tây nam', 135),
            ('từ hướng tây sang hướng đông', 'từ hướng đông nam sang hướng tây bắc', 135),
            ('từ hướng bắc sang hướng nam', 'từ hướng đông nam sang hướng tây bắc', 135),
            ('từ hướng bắc sang hướng nam', 'từ hướng tây nam sang hướng đông bắc', 135),
            ('từ hướng nam sang hướng bắc', 'từ hướng đông bắc sang hướng tây nam', 135),
            ('từ hướng nam sang hướng bắc', 'từ hướng tây bắc sang hướng đông nam', 135)
        ]
        huong_mb, huong_gio, goc = random.choice(ds_huong)
        v0 = randint(50, 85) * 10
        v1 = randint(5, 16) * 5
        if goc == 45:
            cos_val = math.sqrt(2) / 2
            cos_tex = '\\dfrac{\\sqrt{2}}{2}'
        else:
            cos_val = -math.sqrt(2) / 2
            cos_tex = '\\left(-\\dfrac{\\sqrt{2}}{2}\\right)'
        v2_sq = v0 * v0 + v1 * v1 + 2 * v0 * v1 * cos_val
        v2_val = math.sqrt(v2_sq)
        v2_sq_str = str(Decimal(str(v2_sq)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        v2_dec_str = str(Decimal(str(v2_val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)).replace('.', ',')
        kq = int(Decimal(str(v2_val)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
        noidungcauhoi = (
            'Một máy bay đang bay %s với tốc độ $%d$ (km/h) thì gặp luồng gió thổi %s với tốc độ $%d$ (km/h). Máy bay bị thay đổi vận tốc sau khi gặp gió thổi. Tốc độ mới của máy bay (làm tròn kết quả đến hàng đơn vị theo đơn vị km/h) bằng bao nhiêu?'
        ) % (huong_mb, v0, huong_gio, v1)
        loigiai = (
            'Gọi $\\vec{v}_0$ là vận tốc của máy bay khi không có gió thì $|\\vec{v}_0|=%d$ (km/h). \\\\ '
            'Gọi $\\vec{v}_1$ là vận tốc của gió thì $|\\vec{v}_1|=%d$ (km/h); $\\vec{v}_2$ là vận tốc của máy bay khi có gió. \\\\ '
            'Ta có: $\\vec{v}_2=\\vec{v}_0+\\vec{v}_1$ mà theo giả thiết $(\\vec{v}_1,\\vec{v}_0)=%d^\\circ$ nên ta có: \\\\ '
            '$\\vec{v}_2^2=(\\vec{v}_0+\\vec{v}_1)^2=\\vec{v}_0^2+\\vec{v}_1^2+2\\vec{v}_0\\cdot\\vec{v}_1=|\\vec{v}_0|^2+|\\vec{v}_1|^2+2|\\vec{v}_0|\\cdot|\\vec{v}_1|\\cdot\\cos %d^\\circ$ \\\\ '
            '$=%d^2+%d^2+2\\cdot %d\\cdot %d\\cdot %s\\approx %s$ suy ra $|\\vec{v}_2|\\approx %s$ (km/h). \\\\ '
            'Làm tròn kết quả đến hàng đơn vị ta được tốc độ mới của máy bay khoảng $%d$ (km/h).'
        ) % (v0, v1, goc, goc, v0, v1, v0, v1, cos_tex, v2_sq_str, v2_dec_str, kq)
        loigiai = loigiai.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content
