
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


def bt_dang19_p4_b5_c2_hh10(self):
    def fmt_len(vx,vy,name):
        v2x=sp.simplify(vx**2)
        v2y=sp.simplify(vy**2)
        d=sp.simplify(sp.sqrt(v2x+v2y))
        if v2x==0 or v2y==0:
            return '%s=%s'%(name,latex(d))
        return '%s=\\sqrt{%s+%s}=%s'%(name,latex(v2x),latex(v2y),latex(d))
    lisdang=['1','2','3']
    dang=random.choice(lisdang)
    if dang=='1':
        orient=random.choice([0,1])
        k=randint(1,6)
        s=random.choice([-1,1])
        x0=randint(-4,4)
        y0=randint(-4,4)
        if orient==0:
            xB,yB=x0*sp.sqrt(3),sp.Integer(y0)
            xC,yC=(x0+2*k)*sp.sqrt(3),sp.Integer(y0)
            xA,yA=(x0+k)*sp.sqrt(3),sp.Integer(y0+s*k)
        else:
            xB,yB=sp.Integer(x0),y0*sp.sqrt(3)
            xC,yC=sp.Integer(x0),(y0+2*k)*sp.sqrt(3)
            xA,yA=sp.Integer(x0+s*k),(y0+k)*sp.sqrt(3)
        kl_goc='Suy ra $\\widehat{A}=120^\\circ$ và vì tam giác $ABC$ cân tại $A$ nên $\\widehat{B}=\\widehat{C}=30^\\circ$.\n'
    if dang=='2':
        orient=random.choice([0,1])
        k=randint(1,6)
        s=random.choice([-1,1])
        x0=randint(-4,4)
        y0=randint(-4,4)
        if orient==0:
            xB,yB=sp.Integer(x0),y0*sp.sqrt(3)
            xC,yC=sp.Integer(x0+2*k),y0*sp.sqrt(3)
            xA,yA=sp.Integer(x0+k),(y0+s*k)*sp.sqrt(3)
        else:
            xB,yB=x0*sp.sqrt(3),sp.Integer(y0)
            xC,yC=x0*sp.sqrt(3),sp.Integer(y0+2*k)
            xA,yA=(x0+s*k)*sp.sqrt(3),sp.Integer(y0+k)
        kl_goc='Suy ra $\\widehat{A}=60^\\circ$ và vì tam giác $ABC$ đều nên $\\widehat{A}=\\widehat{B}=\\widehat{C}=60^\\circ$.\n'
    if dang=='3':
        x0=randint(-5,5)
        y0=randint(-5,5)
        p=random.choice([-4,-3,-2,-1,1,2,3,4])
        q=random.choice([-4,-3,-2,-1,1,2,3,4])
        s=random.choice([-1,1])
        xA,yA=sp.Integer(x0),sp.Integer(y0)
        xB,yB=sp.Integer(x0+p),sp.Integer(y0+q)
        xC,yC=sp.Integer(x0-s*q),sp.Integer(y0+s*p)
        kl_goc='Suy ra $\\widehat{A}=90^\\circ$ và vì tam giác $ABC$ cân tại $A$ nên $\\widehat{B}=\\widehat{C}=45^\\circ$.\n'
    xAB,yAB=sp.simplify(xB-xA),sp.simplify(yB-yA)
    xBC,yBC=sp.simplify(xC-xB),sp.simplify(yC-yB)
    xCA,yCA=sp.simplify(xA-xC),sp.simplify(yA-yC)
    AB=sp.simplify(sp.sqrt(xAB**2+yAB**2))
    BC=sp.simplify(sp.sqrt(xBC**2+yBC**2))
    CA=sp.simplify(sp.sqrt(xCA**2+yCA**2))
    sum_sq=sp.simplify(AB**2+CA**2)
    bc_sq=sp.simplify(BC**2)
    denom=sp.simplify(2*AB*CA)
    cosA=sp.simplify((sum_sq-bc_sq)/denom)
    noidungcauhoi=('Cho các điểm $A(%s;%s)$, $B(%s;%s)$, $C(%s;%s)$.\\\\\n'
                   'a) Tính các cạnh của tam giác $ABC$.\\\\\n'
                   'b) Tính các góc của tam giác $ABC$.\n'%(latex(xA),latex(yA),latex(xB),latex(yB),latex(xC),latex(yC)))
    loigiai=('\\begin{enumEX}[a)]{1}\n'
             '\\item Ta có $\\overrightarrow{AB}=(%s;%s) \\Rightarrow %s$; $\\overrightarrow{BC}=(%s;%s) \\Rightarrow %s$;\\\\\n'
             '$\\overrightarrow{CA}=(%s;%s) \\Rightarrow %s$.\n'
             '\\item Ta có: $\\cos A=\\frac{AB^2+AC^2-BC^2}{2\\cdot AB\\cdot AC}=\\frac{%s-%s}{%s}=%s$.\\\\\n'
             '%s'
             '\\end{enumEX}\n'%(latex(xAB),latex(yAB),fmt_len(xAB,yAB,'AB'),latex(xBC),latex(yBC),fmt_len(xBC,yBC,'BC'),latex(xCA),latex(yCA),fmt_len(xCA,yCA,'CA'),latex(sum_sq),latex(bc_sq),latex(denom),latex(cosA),kl_goc))
    noidungcauhoi=noidungcauhoi.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    loigiai=loigiai.replace('- -','+').replace('+ -','-').replace('--','+').replace('+-','-')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content
