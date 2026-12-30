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


def bt_dang10_p3_b4_c1_hh11(self):
    # Chọn tỉ số SM/SB = SN/SD = p/q sao cho SK/SC = p/(2q - p) là số thập phân hữu hạn
    configs = [
        (1, 3),
        (2, 5),
        (4, 7),
        (2, 3),
        (3, 4),
        (6, 7),
    ]
    p_val, q_val = random.choice(configs)

    # Tỉ số IO/IS = (q - p)/p và SK/SC = p/(2q - p)
    io_is = Rational(q_val - p_val, p_val)
    kc_ks = 2 * io_is
    sk_sc = Rational(p_val, 2 * q_val - p_val)

    dec_val = (Decimal(sk_sc.p) / Decimal(sk_sc.q)).normalize()
    kq_str = format(dec_val, 'f').replace('.', ',')

    # Hình vẽ TikZ chuẩn hóa (không random tọa độ, màu black, nét 1pt, điểm 1pt)
    hinhve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (S) at (1.8,4.2);\n'
        '\\coordinate (D) at (1.0,0.0);\n'
        '\\coordinate (C) at (4.5,0.0);\n'
        '\\coordinate (A) at (2.5,1.2);\n'
        '\\coordinate (B) at (6.0,1.2);\n'
        '\\coordinate (O) at (3.5,0.6);\n'
        '\\coordinate (M) at (3.9,2.7);\n'
        '\\coordinate (N) at (1.4,2.1);\n'
        '\\coordinate (I) at (2.65,2.4);\n'
        '\\coordinate (K) at (2.7,2.8);\n'
        '\\coordinate (E) at (2.6,2.0);\n'
        '\\draw[line width=1pt] (S)--(D)--(C)--(B)--(S) (S)--(C);\n'
        '\\draw[line width=1pt, dashed] (D)--(A)--(B) (S)--(A) (A)--(C) (B)--(D) (S)--(O) (M)--(N) (A)--(M) (A)--(N) (A)--(K) (O)--(E);\n'
        '\\fill (S) circle (1pt) node[above left] {$S$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (M) circle (1pt) node[above right] {$M$};\n'
        '\\fill (N) circle (1pt) node[left] {$N$};\n'
        '\\fill (I) circle (1pt) node[above left] {$I$};\n'
        '\\fill (K) circle (1pt) node[above right] {$K$};\n'
        '\\fill (E) circle (1pt) node[left] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. '
        'Trên các cạnh $SB, SD$ lần lượt lấy các điểm $M, N$ sao cho $\\dfrac{SM}{SB} = \\dfrac{SN}{SD} = \\dfrac{%s}{%s}$; '
        '$K$ là giao điểm của mặt phẳng $(AMN)$ và đường thẳng $SC$. '
        'Tỉ số $\\dfrac{SK}{SC}$ bằng bao nhiêu? \n'
        % (p_val, q_val)
    )

    # Nội dung lời giải chi tiết
    loigiai = (
        '%s\n'
        'Gọi $O = AC \\cap BD$. \\\\ \n'
        'Trong $(SBD)$, vì $\\dfrac{SM}{SB} = \\dfrac{SN}{SD} = \\dfrac{%s}{%s}$ nên theo định lí Thales đảo ta có $MN // BD$. \\\\ \n'
        'Gọi $I = SO \\cap MN$, khi đó $\\dfrac{SI}{SO} = \\dfrac{SM}{SB} = \\dfrac{%s}{%s} \\Rightarrow \\dfrac{IO}{IS} = \\dfrac{%s - %s}{%s} = %s$. \\\\ \n'
        'Trong $(SAC)$, gọi $K = AI \\cap SC$. Vì $K \\in AI \\subset (AMN)$ và $K \\in SC$ nên $K = SC \\cap (AMN)$. \\\\ \n'
        'Trong $(SAC)$, qua $O$ kẻ $OE // SC$ ($E \\in AK$). Theo định lí Thales, ta có: \\\\ \n'
        '\\hspace*{1cm} $\\dfrac{AC}{AO} = \\dfrac{KC}{OE}$ (1) và $\\dfrac{IO}{IS} = \\dfrac{OE}{KS}$ (2). \\\\ \n'
        'Nhân vế với vế của (1) và (2), ta được: \\\\ \n'
        '\\hspace*{1cm} $\\dfrac{AC}{AO} \\cdot \\dfrac{IO}{IS} = \\dfrac{KC}{OE} \\cdot \\dfrac{OE}{KS} \\Rightarrow \\dfrac{KC}{KS} = 2 \\cdot %s = %s$. \\\\ \n'
        'Vì $K$ nằm giữa $S$ và $C$ nên $SC = SK + KC$, suy ra: \\\\ \n'
        '\\hspace*{1cm} $\\dfrac{SC}{SK} = 1 + \\dfrac{KC}{KS} = 1 + %s = %s \\Rightarrow \\dfrac{SK}{SC} = %s = %s$. \\\\ \n'
        'Vậy tỉ số $\\dfrac{SK}{SC} = %s$.'
        % (
            hinhve,
            p_val, q_val,
            p_val, q_val, q_val, p_val, p_val, latex(io_is),
            latex(io_is), latex(kc_ks),
            latex(kc_ks), latex(1 + kc_ks), latex(sk_sc), kq_str,
            kq_str,
        )
    )

    # Đáp án
    dapan = ' \\shortans[0]{$%s$} ' % kq_str

    # Xuất câu hỏi chuẩn cấu trúc dang1_p3_b1_c1_ds12.py
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n'
               + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content

