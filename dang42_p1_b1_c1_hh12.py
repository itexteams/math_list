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


def bt_dang42_p1_b1_c1_hh12(self):
    # Nhóm mệnh đề SAI: (tex, giai_thich)
    false_opp_pool = [
        ('AB', 'CD'), ('BA', 'DC'), ('AD', 'CB'), ('DA', 'BC'),
        ("A'B'", "C'D'"), ("A'D'", "C'B'"), ('AB', "C'D'"), ('AD', "C'B'"),
        ("AA'", "C'C"), ("BB'", "D'D"), ("CC'", "A'A"),
    ]
    fp1, fp2 = random.choice(false_opp_pool)
    false_opp_tex = '$\\overrightarrow{%s} = \\overrightarrow{%s}$' % (fp1, fp2)
    false_opp_exp = (
        'Mệnh đề $\\overrightarrow{%s} = \\overrightarrow{%s}$ là sai vì hai vectơ $\\overrightarrow{%s}$ và $\\overrightarrow{%s}$ '
        'tuy có cùng độ dài nhưng ngược hướng nhau (đúng phải là $\\overrightarrow{%s} = -\\overrightarrow{%s}$).'
        % (fp1, fp2, fp1, fp2, fp1, fp2)
    )

    false_sum_pool = [
        ('AC', "B'C'", "C'D'", 'AC', "B'D'"),
        ('CA', 'AB', 'AD', 'CA', 'AC'),
        ("A'C'", 'BC', 'CD', "A'C'", 'BD'),
        ('BD', 'AB', 'AD', 'BD', 'AC'),
        ("B'D'", 'AB', 'BC', "B'D'", 'AC'),
    ]
    f_lhs, f_t1, f_t2, _, f_true_sum = random.choice(false_sum_pool)
    false_sum_tex = '$\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$' % (f_lhs, f_t1, f_t2)
    false_sum_exp = (
        'Mệnh đề $\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$ là sai vì $\\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s} \\ne \\overrightarrow{%s}$.'
        % (f_lhs, f_t1, f_t2, f_t1, f_t2, f_true_sum, f_lhs)
    )

    false_mode = random.choice(['opp', 'opp', 'sum'])
    if false_mode == 'opp':
        false_tex, false_exp = false_opp_tex, false_opp_exp
    else:
        false_tex, false_exp = false_sum_tex, false_sum_exp

    # Nhóm 1 mệnh đề ĐÚNG: Đẳng thức độ dài hai vectơ đối nhau hoặc bằng nhau
    mag_pool = [
        (fp1, fp2),
        ('AB', 'CD'), ('AD', 'BC'), ("A'B'", "C'D'"), ("A'D'", "B'C'"),
        ("AA'", "CC'"), ("BB'", "D'D"), ('AB', "C'D'"), ('BC', "A'D'"),
    ]
    mp1, mp2 = random.choice(mag_pool)
    true_mag_tex = '$\\left|\\overrightarrow{%s}\\right| = \\left|\\overrightarrow{%s}\\right|$' % (mp1, mp2)
    true_mag_exp = (
        'Mệnh đề $\\left|\\overrightarrow{%s}\\right| = \\left|\\overrightarrow{%s}\\right|$ là đúng vì hai cạnh đối của hình hộp có độ dài bằng nhau.'
        % (mp1, mp2)
    )

    # Nhóm 2 mệnh đề ĐÚNG: Quy tắc hình bình hành trên một mặt của hình hộp
    hbh_pool = [
        ('AC', 'AB', 'AD', 'ABCD'),
        ('CA', 'CB', 'CD', 'ABCD'),
        ('BD', 'BA', 'BC', 'ABCD'),
        ("A'C'", "A'B'", "A'D'", "A'B'C'D'"),
        ("B'D'", "B'A'", "B'C'", "A'B'C'D'"),
        ("AB'", 'AB', "AA'", "ABB'A'"),
        ("AD'", 'AD', "AA'", "ADD'A'"),
        ("BC'", 'BC', "BB'", "BCC'B'"),
    ]
    h_res, h_v1, h_v2, h_face = random.choice(hbh_pool)
    true_hbh_tex = '$\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$' % (h_res, h_v1, h_v2)
    true_hbh_exp = (
        'Mệnh đề $\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$ là đúng theo quy tắc hình bình hành trên mặt $%s$.'
        % (h_res, h_v1, h_v2, h_face)
    )

    # Nhóm 3 mệnh đề ĐÚNG: Quy tắc hình bình hành kết hợp vectơ cạnh đối song song (hoặc quy tắc hình hộp)
    shift_pool = [
        ('AC', "B'C'", "D'C'", 'AD', 'AB', 'AC'),
        ('AC', "A'B'", "B'C'", 'AB', 'BC', 'AC'),
        ('BD', "B'A'", "A'D'", 'BA', 'AD', 'BD'),
        ("A'C'", 'AB', 'AD', "A'B'", "A'D'", "A'C'"),
        ("AB'", 'DC', "DD'", 'AB', "AA'", "AB'"),
        ("AD'", 'BC', "CC'", 'AD', "AA'", "AD'"),
        ("BC'", 'AD', "AA'", 'BC', "BB'", "BC'"),
    ]
    s_lhs, s_t1, s_t2, s_eq1, s_eq2, s_sum = random.choice(shift_pool)
    true_shift_tex = '$\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$' % (s_lhs, s_t1, s_t2)
    true_shift_exp = (
        'Mệnh đề $\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$ là đúng vì $\\overrightarrow{%s} = \\overrightarrow{%s}$ và $\\overrightarrow{%s} = \\overrightarrow{%s}$ nên $\\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s}$.'
        % (s_lhs, s_t1, s_t2, s_t1, s_eq1, s_t2, s_eq2, s_t1, s_t2, s_eq1, s_eq2, s_sum)
    )

    # Kiểm tra trùng lặp (trường hợp rất hiếm nếu random trúng nhau)
    while true_shift_tex == true_hbh_tex:
        s_lhs, s_t1, s_t2, s_eq1, s_eq2, s_sum = random.choice(shift_pool)
        true_shift_tex = '$\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$' % (s_lhs, s_t1, s_t2)
        true_shift_exp = (
            'Mệnh đề $\\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s}$ là đúng vì $\\overrightarrow{%s} = \\overrightarrow{%s}$ và $\\overrightarrow{%s} = \\overrightarrow{%s}$ nên $\\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s} + \\overrightarrow{%s} = \\overrightarrow{%s}$.'
            % (s_lhs, s_t1, s_t2, s_t1, s_eq1, s_t2, s_eq2, s_t1, s_t2, s_eq1, s_eq2, s_sum)
        )

    # Hình vẽ minh họa hình hộp ABCD.A'B'C'D' bằng TikZ cố định tọa độ điểm
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (1.5,-1);\n'
        '\\coordinate (C) at (5,-1);\n'
        '\\coordinate (D) at (3.5,0);\n'
        '\\coordinate (Ap) at (0.8,2.6);\n'
        '\\coordinate (Bp) at (2.3,1.6);\n'
        '\\coordinate (Cp) at (5.8,1.6);\n'
        '\\coordinate (Dp) at (4.3,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(Cp)--(Bp)--(Ap)--cycle;\n'
        '\\draw[line width=1pt] (B)--(Bp) (Ap)--(Dp)--(Cp);\n'
        '\\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(Dp);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (Ap) circle (1pt) node[above left] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[below right] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[right] {$C\'$};\n'
        '\\fill (Dp) circle (1pt) node[above right] {$D\'$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hình hộp $ABCD.A\'B\'C\'D\'$ (minh họa như hình vẽ).\n'
        '%s\n'
        'Mệnh đề nào sau đây \\textbf{sai}?\n'
        % hinh_ve
    )

    # Các phương án (không có dấu chấm ở cuối, phương án sai là đáp án cần chọn)
    da_d = '\\True %s' % false_tex
    da_s1 = true_mag_tex
    da_s2 = true_hbh_tex
    da_s3 = true_shift_tex

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Xét các mệnh đề với hình hộp $ABCD.A\'B\'C\'D\'$:\\\\\n'
        '- %s\\\\\n'
        '- %s\\\\\n'
        '- %s\\\\\n'
        '- %s\\\\\n'
        'Vậy mệnh đề sai là %s.'
        % (
            true_mag_exp,
            true_hbh_exp,
            true_shift_exp,
            false_exp,
            false_tex,
        )
    )

    # Xuất câu trắc nghiệm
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
