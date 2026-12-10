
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


def bt_dang20_p3_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
    bo_so = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20), (10, 24, 26), (20, 21, 29), (18, 24, 30), (16, 30, 34)]
    m, n, c = random.choice(bo_so)
    w = random.choice([5, 10, 15, 20, 25, 30, 40, 50])
    P_val = w * c
    kq = Integer(m + n)
    tikz_de = (
        r'\begin{center}' + '\n'
        r'\begin{tikzpicture}[line width=1pt, >=stealth, scale=0.9]' + '\n'
        r'\coordinate (O) at (0,0);' + '\n'
        r'\coordinate (C1) at (-1.8,1.9);' + '\n'
        r'\coordinate (T1) at (-1.56,2.08);' + '\n'
        r'\coordinate (L1) at (-2.1,1.9);' + '\n'
        r'\coordinate (C2) at (2.1,1.2);' + '\n'
        r'\coordinate (T2) at (1.92,1.44);' + '\n'
        r'\coordinate (R2) at (2.4,1.2);' + '\n'
        r'\fill[gray!35] (-2.25,2.8) rectangle (-1.35,2.95);' + '\n'
        r'\draw (-2.25,2.8) -- (-1.35,2.8);' + '\n'
        r'\fill[gray!35] (1.65,2.1) rectangle (2.55,2.25);' + '\n'
        r'\draw (1.65,2.1) -- (2.55,2.1);' + '\n'
        r'\draw (O) -- (T1);' + '\n'
        r'\draw (O) -- (T2);' + '\n'
        r'\draw (L1) -- (-2.1,0.2);' + '\n'
        r'\draw (R2) -- (2.4,0);' + '\n'
        r'\draw (O) -- (0,-0.75);' + '\n'
        r'\draw (-0.15,0.2) -- (0.05,0.35) -- (0.2,0.15);' + '\n'
        r'\filldraw[fill=white] (C1) circle (0.3);' + '\n'
        r'\draw (C1) -- (-1.8,2.8);' + '\n'
        r'\fill (C1) circle (1.5pt);' + '\n'
        r'\filldraw[fill=white] (C2) circle (0.3);' + '\n'
        r'\draw (C2) -- (2.1,2.1);' + '\n'
        r'\fill (C2) circle (1.5pt);' + '\n'
        r'\foreach \ya/\yb in {0.2/0.4, 0.45/0.65, 0.7/0.9, 0.95/1.15}{\filldraw[fill=gray!30] (-2.43,\ya) rectangle (-1.77,\yb);}' + '\n'
        r'\foreach \ya/\yb in {0/0.2, 0.25/0.45, 0.5/0.7}{\filldraw[fill=gray!30] (2.07,\ya) rectangle (2.73,\yb);}' + '\n'
        r'\filldraw[fill=gray!75] (-0.32,-0.75) rectangle (0.32,-1.95);' + '\n'
        r'\filldraw[fill=white] (O) circle (2pt);' + '\n'
        r'\node[below left] at (-0.05,-0.02) {$O$};' + '\n'
        r'\node[right] at (-1.42,2.15) {$M$};' + '\n'
        r'\node[left] at (1.78,1.55) {$N$};' + '\n'
        r'\end{tikzpicture}' + '\n'
        r'\end{center}'
    )
    tikz_lg = (
        r'\begin{center}' + '\n'
        r'\begin{tikzpicture}[line width=1pt, >=stealth, scale=0.9]' + '\n'
        r'\coordinate (O) at (0,0);' + '\n'
        r'\coordinate (C1) at (-1.8,1.9);' + '\n'
        r'\coordinate (T1) at (-1.56,2.08);' + '\n'
        r'\coordinate (L1) at (-2.1,1.9);' + '\n'
        r'\coordinate (C2) at (2.1,1.2);' + '\n'
        r'\coordinate (T2) at (1.92,1.44);' + '\n'
        r'\coordinate (R2) at (2.4,1.2);' + '\n'
        r'\coordinate (A1) at (-0.96,1.28);' + '\n'
        r'\coordinate (A2) at (0.96,0.72);' + '\n'
        r'\coordinate (F) at (0,2);' + '\n'
        r'\fill[gray!35] (-2.25,2.8) rectangle (-1.35,2.95);' + '\n'
        r'\draw (-2.25,2.8) -- (-1.35,2.8);' + '\n'
        r'\fill[gray!35] (1.65,2.1) rectangle (2.55,2.25);' + '\n'
        r'\draw (1.65,2.1) -- (2.55,2.1);' + '\n'
        r'\draw (O) -- (T1);' + '\n'
        r'\draw (O) -- (T2);' + '\n'
        r'\draw (L1) -- (-2.1,0.2);' + '\n'
        r'\draw (R2) -- (2.4,0);' + '\n'
        r'\draw (O) -- (0,-0.75);' + '\n'
        r'\draw (A1) -- (F) -- (A2);' + '\n'
        r'\draw[->] (O) -- (A1) node[midway, below left] {$\overrightarrow{F_1}$};' + '\n'
        r'\draw[->] (O) -- (A2) node[midway, below right] {$\overrightarrow{F_2}$};' + '\n'
        r'\draw[->] (O) -- (F) node[above right] {$\overrightarrow{F}$};' + '\n'
        r'\filldraw[fill=white] (C1) circle (0.3);' + '\n'
        r'\draw (C1) -- (-1.8,2.8);' + '\n'
        r'\fill (C1) circle (1.5pt);' + '\n'
        r'\filldraw[fill=white] (C2) circle (0.3);' + '\n'
        r'\draw (C2) -- (2.1,2.1);' + '\n'
        r'\fill (C2) circle (1.5pt);' + '\n'
        r'\foreach \ya/\yb in {0.2/0.4, 0.45/0.65, 0.7/0.9, 0.95/1.15}{\filldraw[fill=gray!30] (-2.43,\ya) rectangle (-1.77,\yb);}' + '\n'
        r'\foreach \ya/\yb in {0/0.2, 0.25/0.45, 0.5/0.7}{\filldraw[fill=gray!30] (2.07,\ya) rectangle (2.73,\yb);}' + '\n'
        r'\filldraw[fill=gray!75] (-0.32,-0.75) rectangle (0.32,-1.95);' + '\n'
        r'\draw[->] (-2.1,0.2) -- (-2.1,-0.55) node[left] {$\overrightarrow{P_1}$};' + '\n'
        r'\draw[->] (2.4,0) -- (2.4,-0.6) node[right] {$\overrightarrow{P_2}$};' + '\n'
        r'\draw[->] (0,-1.95) -- (0,-2.65) node[right] {$\overrightarrow{P}$};' + '\n'
        r'\filldraw[fill=white] (O) circle (2pt);' + '\n'
        r'\node[below left] at (-0.05,-0.02) {$O$};' + '\n'
        r'\node[right] at (-1.42,2.15) {$M$};' + '\n'
        r'\node[left] at (1.78,1.55) {$N$};' + '\n'
        r'\node at (-2.05,2.55) {$1$};' + '\n'
        r'\node at (2.35,1.85) {$2$};' + '\n'
        r'\end{tikzpicture}' + '\n'
        r'\end{center}'
    )
    noidungcauhoi_text = fix_signs(
        r'Người ta mắc lệch hai ròng rọc cố định để treo một vật có trọng lượng $%s\text{ (N)}$. Biết rằng ở mỗi đầu dây của các ròng rọc người ta đặt các quả cân có trọng lượng $%s\text{ (N)}$. Hỏi số quả cân cần thiết để giữ vật cân bằng sao cho hai dây căng vật của hai ròng rọc tạo với nhau một góc $90^\circ$ (như hình vẽ) là bao nhiêu?' % (P_val, w)
    )
    noidungcauhoi = noidungcauhoi_text + '\n' + tikz_de + '\n'
    loigiai_text = fix_signs(
        r'''Gọi trọng lực của các quả cân đặt ở ròng rọc thứ nhất là $\overrightarrow{P_1}$ (tương ứng với $m$ quả cân) và ở ròng rọc thứ hai là $\overrightarrow{P_2}$ (tương ứng với $n$ quả cân). Các lực căng tạo ra bởi các ròng rọc là $\overrightarrow{F_1}$ và $\overrightarrow{F_2}$, $\overrightarrow{P}$ là trọng lực của vật.\\
    Ta có: $\left|\overrightarrow{F_1}\right| = \left|\overrightarrow{P_1}\right| = %sm$; $\left|\overrightarrow{F_2}\right| = \left|\overrightarrow{P_2}\right| = %sn$.\\
    Do vật ở trạng thái cân bằng nên $\left|\overrightarrow{F_1} + \overrightarrow{F_2}\right| = \left|\overrightarrow{F}\right| = \left|\overrightarrow{P}\right| = %s\text{ (N)}$.\\
    Vì $\overrightarrow{F_1} \perp \overrightarrow{F_2}$ nên $\left|\overrightarrow{F_1}\right|^2 + \left|\overrightarrow{F_2}\right|^2 = (%sm)^2 + (%sn)^2 = %s^2 \Rightarrow m^2 + n^2 = %s^2$.\\
    Vì $m, n \in \mathbb{N}^*$ nên $\{m; n\} = \{%s; %s\}$.\\
    Vậy số quả cân cần thiết là $%s + %s = %s$.''' % (w, w, P_val, w, w, P_val, c, m, n, m, n, latex(kq))
    )
    loigiai = tikz_lg + '\n' + loigiai_text
    dapan='\\shortans[0]{$%s$}\n'%(latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content
