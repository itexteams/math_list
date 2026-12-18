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


def bt_dang21_p3_b3_c1_hh12(self):
    def fmt_dec(val):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = '{:f}'.format(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random tham số chuyển động đều theo đường thẳng ở độ cao z_plane
    while True:
        t1 = random.choice([4, 5, 6])
        t2 = random.choice([2, 3])
        if t2 >= t1:
            continue

        dx_unit = -randint(8, 18)
        dy_unit = -randint(3, 10)
        vx = t1 * dx_unit
        vy = t1 * dy_unit

        c_x = randint(24, 44) * 5
        c_y = randint(30, 52) * 5
        b_x = c_x - vx
        b_y = c_y - vy

        d_x = c_x + t2 * dx_unit
        d_y = c_y + t2 * dy_unit
        z_plane = random.choice([7, 8, 9, 10])
        h_num = random.choice([3, 7, 9])

        if d_x > 80 and d_y > 80:
            dz_a = Rational(z_plane) - Rational(h_num, 100)
            ad_sq_rat = Rational(d_x)**2 + Rational(d_y)**2 + dz_a**2
            ad_sq_dec = Decimal(ad_sq_rat.p) / Decimal(ad_sq_rat.q)
            dist_dec = ad_sq_dec.sqrt()
            kq_dec = dist_dec.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
            # Tránh vùng sát ranh giới ,5 để kết quả làm tròn luôn dứt khoát
            if abs(dist_dec - kq_dec) < Decimal('0.45'):
                break

    cd_x = t2 * dx_unit
    cd_y = t2 * dy_unit
    ratio_rat = Rational(t2, t1)
    kq_str = str(int(kq_dec))
    ad_sq_str = fmt_dec(ad_sq_dec)
    dist_2_str = str(dist_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
    dz_a_str = fmt_dec(Decimal(dz_a.p) / Decimal(dz_a.q))

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong không gian với một hệ trục tọa độ $Oxyz$ cho trước có một đơn vị dài trên mỗi trục tương ứng với $1\\text{ km}$ trên thực tế. '
        'Một chiếc máy bay di chuyển theo hướng và tốc độ không đổi từ điểm $B(%s;%s;%s)$ đến điểm $C(%s;%s;%s)$ trong $%s$ phút. '
        'Máy bay tiếp tục giữ nguyên hướng và tốc độ bay trong $%s$ phút tiếp theo thì đến điểm $D(x;y;z)$. '
        'Khi đó, máy bay (ở vị trí $D$) cách đài kiểm soát không lưu đặt tại điểm $A\\left(0;0;\\dfrac{%s}{100}\\right)$ bao nhiêu ki-lô-mét (làm tròn kết quả đến hàng đơn vị)?'
        % (
            str(b_x), str(b_y), str(z_plane),
            str(c_x), str(c_y), str(z_plane),
            str(t1), str(t2), str(h_num),
        )
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % kq_str

    # Nội dung lời giải chi tiết
    loigiai = (
        'Ta có $\\overrightarrow{BC} = (%s - %s;%s - %s;%s - %s) = (%s;%s;0)$ và $\\overrightarrow{CD} = (x - %s; y - %s; z - %s)$.\\\\\n'
        'Vì máy bay di chuyển theo hướng và tốc độ không đổi nên hai vectơ $\\overrightarrow{CD}$ và $\\overrightarrow{BC}$ cùng hướng và tỉ lệ độ dài bằng tỉ lệ thời gian bay:\\\\\n'
        '$\\overrightarrow{CD} = \\dfrac{%s}{%s}\\overrightarrow{BC} = (%s;%s;0)$.\\\\\n'
        'Suy ra $\\begin{cases} x - %s = %s \\\\ y - %s = %s \\\\ z - %s = 0 \\end{cases} \\Leftrightarrow \\begin{cases} x = %s \\\\ y = %s \\\\ z = %s \\end{cases}$, tức là $D(%s;%s;%s)$.\\\\\n'
        'Khoảng cách từ máy bay ở vị trí $D(%s;%s;%s)$ đến đài kiểm soát không lưu $A\\left(0;0;\\dfrac{%s}{100}\\right)$ là:\\\\\n'
        '$AD = \\sqrt{(%s - 0)^2 + (%s - 0)^2 + \\left(%s - \\dfrac{%s}{100}\\right)^2} = \\sqrt{%s^2 + %s^2 + (%s)^2} = \\sqrt{%s} \\approx %s \\approx %s\\text{ (km)}$.\\\\\n'
        'Vậy máy bay cách đài kiểm soát không lưu khoảng $%s\\text{ km}$.'
        % (
            str(c_x), str(b_x), str(c_y), str(b_y), str(z_plane), str(z_plane),
            str(vx), str(vy),
            str(c_x), str(c_y), str(z_plane),
            str(t2), str(t1), str(cd_x), str(cd_y),
            str(c_x), str(cd_x), str(c_y), str(cd_y), str(z_plane),
            str(d_x), str(d_y), str(z_plane), str(d_x), str(d_y), str(z_plane),
            str(d_x), str(d_y), str(z_plane), str(h_num),
            str(d_x), str(d_y), str(z_plane), str(h_num),
            str(d_x), str(d_y), dz_a_str, ad_sq_str, dist_2_str, kq_str,
            kq_str,
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
