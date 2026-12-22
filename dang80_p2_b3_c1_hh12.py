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


def bt_dang80_p2_b3_c1_hh12(self):
    def fmt_pt(pt):
        return '(%s;%s;%s)' % (str(pt[0]), str(pt[1]), str(pt[2]))

    def fmt_num_paren(n):
        if n < 0:
            return '(%s)' % str(n)
        return str(n)

    # Random 3 điểm không thẳng hàng A, B, C sao cho trung điểm I của AB và trọng tâm G đều nguyên
    while True:
        ix = randint(-4, 4)
        iy = randint(-4, 4)
        iz = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])

        hx = randint(-3, 3)
        hy = randint(-3, 3)
        hz = randint(-3, 3)
        if hx == 0 and hy == 0 and hz == 0:
            continue

        ax, ay, az = ix - hx, iy - hy, iz - hz
        bx, by, bz = ix + hx, iy + hy, iz + hz

        gx = randint(-4, 4)
        gy = randint(-4, 4)
        gz = randint(-4, 4)

        cx = 3 * gx - ax - bx
        cy = 3 * gy - ay - by
        cz = 3 * gz - az - bz

        if max(abs(cx), abs(cy), abs(cz)) > 9:
            continue

        ab = (bx - ax, by - ay, bz - az)
        ac = (cx - ax, cy - ay, cz - az)
        cross = (
            ab[1] * ac[2] - ab[2] * ac[1],
            ab[2] * ac[0] - ab[0] * ac[2],
            ab[0] * ac[1] - ab[1] * ac[0],
        )
        if cross != (0, 0, 0):
            break

    A = (ax, ay, az)
    B = (bx, by, bz)
    C = (cx, cy, cz)
    G = (gx, gy, gz)
    I = (ix, iy, iz)

    ab_sq = ab[0] ** 2 + ab[1] ** 2 + ab[2] ** 2
    ab_len_tex = latex(sp.sqrt(ab_sq))

    # Tọa độ D để ABCD là hình bình hành: vector AB = vector DC => D = A + C - B
    D_true = (ax + cx - bx, ay + cy - by, az + cz - bz)
    D_wrong = (ax + bx - cx, ay + by - cy, az + bz - cz)

    # Điểm M(a;b;c) thuộc (Oxy) sao cho MA^2 + MB^2 đạt GTNN là hình chiếu của I lên (Oxy)
    sum_true = ix + iy
    sum_wrong = ix + iy + iz  # khác sum_true vì iz != 0

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho ba điểm $A%s$, $B%s$, $C%s$.'
        % (fmt_pt(A), fmt_pt(B), fmt_pt(C))
    )

    # Ý a: Tọa độ vectơ AB và độ dài |AB|
    ab_wrong = (-ab[0], -ab[1], -ab[2])
    a_da_d = '\\True Tọa độ của vectơ $\\overrightarrow{AB} = %s$ và độ dài $\\left|\\overrightarrow{AB}\\right| = %s$' % (fmt_pt(ab), ab_len_tex)
    a_da_s = 'Tọa độ của vectơ $\\overrightarrow{AB} = %s$ và độ dài $\\left|\\overrightarrow{AB}\\right| = %s$' % (fmt_pt(ab_wrong), ab_len_tex)
    list_a = [a_da_d, a_da_s]
    lg_a_base = (
        'Ta có $\\overrightarrow{AB} = (%s - %s;%s - %s;%s - %s) = %s$.\\\\\n'
        'Độ dài $\\left|\\overrightarrow{AB}\\right| = \\sqrt{%s^2 + %s^2 + %s^2} = \\sqrt{%s} = %s$.'
        % (
            str(bx), fmt_num_paren(ax), str(by), fmt_num_paren(ay), str(bz), fmt_num_paren(az), fmt_pt(ab),
            fmt_num_paren(ab[0]), fmt_num_paren(ab[1]), fmt_num_paren(ab[2]), str(ab_sq), ab_len_tex,
        )
    )
    list_lg_a = [lg_a_base + ' Mệnh đề đúng.', lg_a_base + ' Do đó tọa độ vectơ không phải $%s$. Mệnh đề sai.' % fmt_pt(ab_wrong)]

    # Ý b: Trọng tâm G của tam giác ABC
    G_wrong = (gx, gy, gz + random.choice([-2, -1, 1, 2]))
    b_da_d = '\\True Tọa độ trọng tâm $G$ của tam giác $ABC$ là $G%s$' % fmt_pt(G)
    b_da_s = 'Tọa độ trọng tâm $G$ của tam giác $ABC$ là $G%s$' % fmt_pt(G_wrong)
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Tọa độ trọng tâm $G$ của tam giác $ABC$ là '
        '$G\\left(\\dfrac{%s + %s + %s}{3};\\dfrac{%s + %s + %s}{3};\\dfrac{%s + %s + %s}{3}\\right) = G%s$.'
        % (
            str(ax), fmt_num_paren(bx), fmt_num_paren(cx),
            str(ay), fmt_num_paren(by), fmt_num_paren(cy),
            str(az), fmt_num_paren(bz), fmt_num_paren(cz),
            fmt_pt(G),
        )
    )
    list_lg_b = [lg_b_base + ' Mệnh đề đúng.', lg_b_base + ' Do đó không phải $G%s$. Mệnh đề sai.' % fmt_pt(G_wrong)]

    # Ý c: Tọa độ D sao cho ABCD là hình bình hành
    c_da_d = '\\True Tọa độ điểm $D$ sao cho tứ giác $ABCD$ là hình bình hành là $D%s$' % fmt_pt(D_true)
    c_da_s = 'Tọa độ điểm $D$ sao cho tứ giác $ABCD$ là hình bình hành là $D%s$' % fmt_pt(D_wrong)
    list_c = [c_da_d, c_da_s]
    lg_c_base = (
        'Gọi $D(x_D;y_D;z_D)$. Tứ giác $ABCD$ là hình bình hành khi và chỉ khi $\\overrightarrow{AB} = \\overrightarrow{DC}$'
        ' $\\Leftrightarrow \\begin{cases} %s - x_D = %s \\\\ %s - y_D = %s \\\\ %s - z_D = %s \\end{cases}'
        ' \\Leftrightarrow \\begin{cases} x_D = %s \\\\ y_D = %s \\\\ z_D = %s \\end{cases}$, hay $D%s$.'
        % (
            str(cx), str(ab[0]), str(cy), str(ab[1]), str(cz), str(ab[2]),
            str(D_true[0]), str(D_true[1]), str(D_true[2]), fmt_pt(D_true),
        )
    )
    list_lg_c = [lg_c_base + ' Mệnh đề đúng.', lg_c_base + ' Do đó không phải $D%s$. Mệnh đề sai.' % fmt_pt(D_wrong)]

    # Ý d: Điểm M trên (Oxy) sao cho MA^2 + MB^2 đạt GTNN
    d_da_d = '\\True Điểm $M(a;b;c)$ nằm trên mặt phẳng $(Oxy)$ sao cho $MA^2 + MB^2$ đạt giá trị nhỏ nhất, khi đó $a + b + c = %s$' % str(sum_true)
    d_da_s = 'Điểm $M(a;b;c)$ nằm trên mặt phẳng $(Oxy)$ sao cho $MA^2 + MB^2$ đạt giá trị nhỏ nhất, khi đó $a + b + c = %s$' % str(sum_wrong)
    list_d = [d_da_d, d_da_s]
    lg_d_base = (
        'Gọi $I%s$ là trung điểm của đoạn thẳng $AB$. Ta có:\\\\\n'
        '$MA^2 + MB^2 = \\left(\\overrightarrow{MI} + \\overrightarrow{IA}\\right)^2 + \\left(\\overrightarrow{MI} + \\overrightarrow{IB}\\right)^2 = 2MI^2 + \\dfrac{AB^2}{2}$.\\\\\n'
        'Do đó $MA^2 + MB^2$ đạt giá trị nhỏ nhất khi và chỉ khi $MI$ nhỏ nhất, tức là $M$ là hình chiếu vuông góc của $I%s$ lên mặt phẳng $(Oxy)$, suy ra $M(%s;%s;0)$.\\\\\n'
        'Khi đó $a = %s$, $b = %s$, $c = 0$ nên $a + b + c = %s$.'
        % (fmt_pt(I), fmt_pt(I), str(ix), str(iy), str(ix), str(iy), str(sum_true))
    )
    list_lg_d = [lg_d_base + ' Mệnh đề đúng.', lg_d_base + ' Do đó không phải $%s$. Mệnh đề sai.' % str(sum_wrong)]

    # Chọn tổ hợp sao cho 1 <= số ý đúng <= 3
    while True:
        ia = random.choice([0, 1])
        ib = random.choice([0, 1])
        ic = random.choice([0, 1])
        id_ = random.choice([0, 1])
        answers = [list_a[ia], list_b[ib], list_c[ic], list_d[id_]]
        true_count = sum('\\True' in ans for ans in answers)
        if 1 <= true_count <= 3:
            break

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(list_a[ia]) + '}\n'
        '{' + str(list_b[ib]) + '}\n'
        '{' + str(list_c[ic]) + '}\n'
        '{' + str(list_d[id_]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(list_lg_a[ia]) + '\n'
        '\\item ' + str(list_lg_b[ib]) + '\n'
        '\\item ' + str(list_lg_c[ic]) + '\n'
        '\\item ' + str(list_lg_d[id_]) + '\n'
        '\\end{enumEX}\n}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
