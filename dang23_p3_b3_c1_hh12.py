import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP
def bt_dang23_p3_b3_c1_hh12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Chọn bộ ba Pytago (u1, u2, d) để vectơ chỉ phương của Delta đẹp
        u_list = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13)]
        u1, u2, d_vec = random.choice(u_list)
        k_q = randint(10, 20)
        qx = k_q * u1
        qy = k_q * u2
        qz = 0
    
        # Chọn tọa độ A và B sao cho AM + MB có thể tính toán gọn và khác phía so với mặt phẳng chứa Delta vuông góc (Oxy)
        while True:
            tA = randint(10, 30)
            tB = randint(tA + 15, tA + 35)
            hA_perp = randint(3, 12) * d_vec
            hB_perp = randint(3, 12) * d_vec
            
            # A nằm về một phía của Delta, B nằm về phía đối diện trong mặt phẳng (Oxy)
            ax_val = u1 * tA + u2 * (hA_perp // d_vec)
            ay_val = u2 * tA - u1 * (hA_perp // d_vec)
            az_val = randint(15, 35)
    
            bx_val = u1 * tB - u2 * (hB_perp // d_vec)
            by_val = u2 * tB + u1 * (hB_perp // d_vec)
            bz_val = randint(5, 20)
    
            # Khoảng cách từ A đến Delta: d(A, Delta) = sqrt(hA_perp^2 + az^2)
            dA_sq = hA_perp**2 + az_val**2
            # Khoảng cách từ B đến Delta: d(B, Delta) = sqrt(hB_perp^2 + bz^2)
            dB_sq = hB_perp**2 + bz_val**2
            
            dA = math.sqrt(dA_sq)
            dB = math.sqrt(dB_sq)
            
            # Khoảng cách giữa hai hình chiếu H_A và H_B trên Delta
            HA_HB = (tB - tA) * d_vec
            
            # Quãng đường ngắn nhất AM + MB = sqrt((HA_HB)^2 + (dA + dB)^2)
            ans_val = math.sqrt(HA_HB**2 + (dA + dB)**2)
            
            if 10 < ans_val < 9999:
                break
    
        number = Decimal(str(ans_val))
        kq = number.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
    
        dA_sym = sqrt(dA_sq)
        dB_sym = sqrt(dB_sq)
        
        # Các hệ số cho lời giải dùng vectơ cùng phương
        d_vec_sq = d_vec**2
        bA_coeff = 2 * (u1 * ax_val + u2 * ay_val)
        cA_coeff = ax_val**2 + ay_val**2 + az_val**2
        bB_coeff = 2 * (u1 * bx_val + u2 * by_val)
        cB_coeff = bx_val**2 + by_val**2 + bz_val**2
    
        # Hình vẽ TikZ (\definecolor và \def\islandpath đã đặt bên trong tikzpicture)
        tikz_code = ('''\\begin{center}
    \\begin{tikzpicture}[
    	>=Latex,
    	axis/.style={->, line width=1.45pt, color=axisBlue},
    	point/.style={circle, shading=ball, ball color=red!95!white, draw=red!50!black, line width=0.4pt, inner sep=2.2pt},
    	anglelbl/.style={font=\\large}
    	]
    	\\definecolor{skyTop}{RGB}{78, 158, 240}
    	\\definecolor{skyMid}{RGB}{128, 198, 250}
    	\\definecolor{skyHor}{RGB}{196, 230, 250}
    	\\definecolor{seaHor}{RGB}{92, 170, 222}
    	\\definecolor{seaMid}{RGB}{44, 138, 202}
    	\\definecolor{seaDeep}{RGB}{26, 104, 172}
    	\\definecolor{seaShallow}{RGB}{70, 178, 176}
    	\\definecolor{farIsle}{RGB}{66, 112, 142}
    	\\definecolor{farIsleL}{RGB}{96, 142, 168}
    	\\definecolor{leafDark}{RGB}{20, 66, 26}
    	\\definecolor{leafMid}{RGB}{50, 124, 36}
    	\\definecolor{leafLight}{RGB}{104, 172, 48}
    	\\definecolor{leafSun}{RGB}{170, 208, 84}
    	\\definecolor{rockDark}{RGB}{104, 92, 78}
    	\\definecolor{rockMid}{RGB}{170, 156, 134}
    	\\definecolor{rockLight}{RGB}{232, 222, 200}
    	\\definecolor{shipBlue}{RGB}{24, 92, 156}
    	\\definecolor{shipBlueDark}{RGB}{14, 58, 108}
    	\\definecolor{axisBlue}{RGB}{16, 56, 138}
    	\\def\\islandpath{%
    		(0,1.80) -- (0,2.01)
    		plot[smooth] coordinates {(0,2.01) (0.71,2.52) (1.36,2.96) (1.86,3.31) (2.36,3.54)
    			(2.86,3.67) (3.43,3.61) (3.93,3.30) (4.43,2.90) (4.86,2.55) (5.18,2.10)}
    		plot[smooth] coordinates {(5.18,2.10) (4.2,1.96) (3.0,1.92) (2.14,1.95) (1.0,1.88) (0,1.80)}
    		-- cycle}
    	\\pgfmathsetseed{77}
    	\\clip (0,0) rectangle (12.4, 6.6);
    	\\shade[top color=skyTop, middle color=skyMid, bottom color=skyHor]
    	(0, 3.85) rectangle (12.4, 6.6);
    	\\fill[skyHor, opacity=0.35] (6.2,3.9) ellipse (7.5 and 0.8);
    	\\foreach \\cx/\\cy/\\w/\\op in {
    		3.0/6.2/3.5/0.22, 7.0/5.9/3.0/0.18, 10.5/5.3/2.5/0.2, 1.5/5.1/2.0/0.22, 8.6/4.2/2.5/0.2}{
    		\\foreach \\i in {1,...,9}{
    			\\pgfmathsetmacro{\\px}{\\cx+(rnd-0.5)*\\w}
    			\\pgfmathsetmacro{\\py}{\\cy+(rnd-0.5)*0.3}
    			\\pgfmathsetmacro{\\pr}{0.4+0.8*rnd}
    			\\fill[white, opacity=\\op] (\\px,\\py) ellipse (\\pr cm and 0.07cm);
    		}
    	}
    	\\foreach \\cx/\\cy/\\w/\\h/\\n in {
    		0.7/4.95/2.0/0.55/20, 4.4/4.55/2.2/0.34/16, 7.5/4.65/3.6/0.62/30,
    		11.2/6.15/2.8/0.55/22, 11.4/4.50/2.2/0.34/14, 9.5/4.40/1.2/0.2/8}{
    		\\foreach \\i in {1,...,\\n}{
    			\\pgfmathsetmacro{\\px}{\\cx+(rnd-0.5)*\\w}
    			\\pgfmathsetmacro{\\py}{\\cy-\\h*0.35+rnd*\\h*0.5}
    			\\pgfmathsetmacro{\\pr}{0.13+0.26*rnd}
    			\\fill[skyMid!55!skyTop!40!white, opacity=0.55]
    			(\\px+0.02,\\py-0.07) ellipse (\\pr*1.25 cm and \\pr*0.7 cm);
    		}
    		\\foreach \\i in {1,...,\\n}{
    			\\pgfmathsetmacro{\\px}{\\cx+(rnd-0.5)*\\w}
    			\\pgfmathsetmacro{\\py}{\\cy-\\h*0.1+rnd*\\h*0.8}
    			\\pgfmathsetmacro{\\pr}{0.12+0.24*rnd}
    			\\fill[white, opacity=0.75]
    			(\\px-0.02,\\py+0.03) ellipse (\\pr*1.15 cm and \\pr*0.75 cm);
    		}
    	}
    	\\fill[farIsle, decorate, decoration={random steps, segment length=4pt, amplitude=0.7pt}]
    	(0,3.80) -- (0,4.00) plot[smooth] coordinates {(0,4.00) (0.4,4.06) (0.9,4.01) (1.4,3.93) (1.93,3.83)}
    	-- (1.93,3.80) -- cycle;
    	\\fill[farIsleL, opacity=0.55] (0.2,3.85) -- (0.5,4.04) -- (1.0,3.99) -- (1.5,3.90) -- (1.9,3.85) -- cycle;
    	\\fill[farIsle, decorate, decoration={random steps, segment length=4pt, amplitude=0.8pt}]
    	(3.57,3.80) -- (3.57,3.85) plot[smooth] coordinates {(3.57,3.85) (4.2,3.92) (4.8,4.00) (5.3,4.08) (5.9,4.16)
    		(6.4,4.12) (7.0,4.04) (7.7,3.98) (8.2,3.91) (8.55,3.85)} -- (8.55,3.80) -- cycle;
    	\\fill[farIsleL, opacity=0.5] (5.0,3.85) -- (5.4,4.07) -- (5.9,4.15) -- (6.4,4.11) -- (6.0,3.85) -- cycle;
    	\\fill[farIsle, decorate, decoration={random steps, segment length=4pt, amplitude=0.6pt}]
    	(10.4,3.80) -- (10.4,3.85) plot[smooth] coordinates {(10.4,3.85) (10.9,3.93) (11.3,3.98) (11.8,3.94) (12.4,3.85)}
    	-- (12.4,3.80) -- cycle;
    	\\fill[skyHor, opacity=0.28] (0,3.80) rectangle (12.4,4.2);
    	\\shade[top color=seaHor, middle color=seaMid, bottom color=seaDeep]
    	(0, 0) rectangle (12.4, 3.85);
    	\\fill[skyHor, opacity=0.25] (6.2,3.8) ellipse (7.0 and 0.5);
    	\\fill[seaShallow, opacity=0.45] (2.2,1.55) ellipse (3.4 and 0.50);
    	\\fill[seaShallow, opacity=0.35] (0.3,1.30) ellipse (1.8 and 0.35);
    	\\draw[white, opacity=0.40, line width=0.7pt] (0, 3.85) -- (12.4, 3.85);
    	\\foreach \\i in {1,...,26}{
    		\\pgfmathsetmacro{\\bx}{12.4*rnd}
    		\\pgfmathsetmacro{\\by}{0.2+3.4*rnd}
    		\\pgfmathsetmacro{\\bw}{0.6+1.8*rnd}
    		\\fill[seaHor, opacity=0.14] (\\bx,\\by) ellipse (\\bw cm and 0.10cm);
    		\\fill[seaDeep, opacity=0.12] (\\bx+0.5,\\by-0.12) ellipse (\\bw cm and 0.09cm);
    	}
    	\\foreach \\i in {1,...,300}{
    		\\pgfmathsetmacro{\\u}{rnd}
    		\\pgfmathsetmacro{\\wy}{3.80-3.75*\\u^1.45}
    		\\pgfmathsetmacro{\\d}{(3.85-\\wy)/3.85}
    		\\pgfmathsetmacro{\\wx}{12.6*rnd-0.1}
    		\\pgfmathsetmacro{\\wl}{0.10+0.80*\\d*(0.5+rnd)}
    		\\pgfmathsetmacro{\\wo}{0.05+0.15*\\d}
    		\\draw[seaDeep!80!black, opacity=\\wo, line width=0.3pt+0.5pt*\\d, line cap=round]
    		(\\wx,\\wy-0.03-0.03*\\d) .. controls (\\wx+\\wl*0.35,\\wy-0.045-0.04*\\d) and (\\wx+\\wl*0.7,\\wy-0.02-0.03*\\d) .. (\\wx+\\wl,\\wy-0.035-0.03*\\d);
    		\\draw[white, opacity=\\wo*1.1, line width=0.25pt+0.45pt*\\d, line cap=round]
    		(\\wx,\\wy) .. controls (\\wx+\\wl*0.35,\\wy+0.03*\\d+0.008) and (\\wx+\\wl*0.7,\\wy-0.015*\\d) .. (\\wx+\\wl,\\wy);
    	}
    	\\coordinate (A) at (3.30, 3.88);
    	\\coordinate (M) at (6.15, 2.05);
    	\\coordinate (B) at (9.20, 3.12);
    	\\coordinate (MH) at (10.55, 2.05);
    	\\coordinate (P1) at (0.85, 1.05);
    	\\coordinate (P2) at (10.35, 1.05);
    	\\coordinate (P3) at (11.85, 3.12);
    	\\coordinate (P4) at (2.35, 3.12);
    	\\fill[white, opacity=0.07] (P1) -- (P2) -- (P3) -- (P4) -- cycle;
    	\\draw[white, line width=1.0pt, opacity=0.8] (P1) -- (P2) -- (P3);
    	\\draw[white, line width=0.8pt, opacity=0.55] (P1) -- (2.15, 1.92);
    	\\draw[white, line width=0.8pt, opacity=0.7] (5.05, 2.05) -- (11.08, 2.05);
    	\\fill[leafDark, opacity=0.30] (2.7,1.80) ellipse (3.2 and 0.14);
    	\\fill[leafDark] \\islandpath;
    	\\begin{scope}
    		\\clip \\islandpath;
    		\\foreach \\row in {0,...,50}{
    			\\foreach \\k in {1,...,24}{
    				\\pgfmathsetmacro{\\tx}{5.4*rnd}
    				\\pgfmathsetmacro{\\ty}{3.80-0.040*\\row+(rnd-0.5)*0.04}
    				\\pgfmathsetmacro{\\tr}{0.07+0.07*rnd+0.02*\\row/50}
    				\\pgfmathtruncatemacro{\\ta}{max(0,min(100,100-(30+45*(\\ty-1.8)/2.0+40*(rnd-0.5)+4*(\\tx-2.5))))}
    				\\fill[leafDark!85!black] (\\tx+0.012,\\ty-0.03) circle (\\tr cm);
    				\\fill[leafDark!\\ta!leafLight] (\\tx,\\ty) circle (\\tr cm);
    				\\fill[leafSun, opacity=0.30] (\\tx+\\tr*0.30,\\ty+\\tr*0.35) circle (\\tr*0.50 cm);
    			}
    		}
    	\\end{scope}
    	\\begin{scope}
    		\\clip (2.20,2.00) -- (2.10,2.45) -- (2.30,2.95) -- (2.62,3.22) -- (2.98,3.28)
    		-- (3.22,3.00) -- (3.42,2.72) -- (3.72,2.42) -- (3.80,2.12) -- (3.55,1.99) -- (2.9,1.95) -- cycle;
    		\\fill[rockMid] (2.0,1.9) rectangle (3.9,3.4);
    		\\foreach \\i in {1,...,70}{
    			\\pgfmathsetmacro{\\cx}{2.0+1.9*rnd}
    			\\pgfmathsetmacro{\\cy}{1.95+1.35*rnd}
    			\\pgfmathsetmacro{\\w}{0.07+0.20*rnd}
    			\\pgfmathsetmacro{\\h}{0.07+0.20*rnd}
    			\\pgfmathtruncatemacro{\\c}{max(5,min(95,15+65*rnd+22*(\\cx-2.6)))}
    			\\fill[rockDark!\\c!rockLight, opacity=0.85]
    			(\\cx-\\w,\\cy-\\h*0.4) -- (\\cx-\\w*0.2,\\cy+\\h) -- (\\cx+\\w,\\cy+\\h*0.5) -- (\\cx+\\w*0.7,\\cy-\\h) -- cycle;
    			\\draw[rockDark, opacity=0.35, line width=0.3pt]
    			(\\cx-\\w,\\cy-\\h*0.4) -- (\\cx-\\w*0.2,\\cy+\\h) -- (\\cx+\\w,\\cy+\\h*0.5);
    		}
    		\\foreach \\i in {1,...,14}{
    			\\pgfmathsetmacro{\\cx}{2.2+1.5*rnd}
    			\\pgfmathsetmacro{\\cy}{2.0+0.9*rnd}
    			\\draw[rockDark!85!black, opacity=0.7, line width=0.45pt]
    			(\\cx,\\cy+0.45) -- (\\cx+0.04,\\cy+0.30) -- (\\cx-0.02,\\cy+0.15) -- (\\cx+0.03,\\cy);
    		}
    		\\fill[leafMid, opacity=0.45] (2.4,3.0) ellipse (0.35 and 0.18);
    		\\fill[leafMid, opacity=0.40] (3.35,2.65) ellipse (0.30 and 0.16);
    	\\end{scope}
    	\\begin{scope}
    		\\clip (3.55,2.00) -- (3.9,2.28) -- (4.4,2.50) -- (4.85,2.34) -- (5.18,2.10) -- (4.9,2.0) -- (4.2,1.96) -- cycle;
    		\\fill[rockMid] (3.4,1.9) rectangle (5.3,2.6);
    		\\foreach \\i in {1,...,32}{
    			\\pgfmathsetmacro{\\cx}{3.5+1.7*rnd}
    			\\pgfmathsetmacro{\\cy}{1.95+0.55*rnd}
    			\\pgfmathsetmacro{\\w}{0.06+0.14*rnd}
    			\\pgfmathsetmacro{\\h}{0.05+0.10*rnd}
    			\\pgfmathtruncatemacro{\\c}{max(5,min(95,20+60*rnd+10*(\\cx-4)))}
    			\\fill[rockDark!\\c!rockLight, opacity=0.85]
    			(\\cx-\\w,\\cy-\\h*0.4) -- (\\cx-\\w*0.2,\\cy+\\h) -- (\\cx+\\w,\\cy+\\h*0.5) -- (\\cx+\\w*0.7,\\cy-\\h) -- cycle;
    		}
    	\\end{scope}
    	\\begin{scope}
    		\\clip (0,1.80) -- (0,2.08) -- (0.9,2.04) -- (1.7,2.00) -- (2.2,1.98) -- (2.1,1.90) -- (1.0,1.86) -- cycle;
    		\\fill[rockDark!40!rockMid] (0,1.8) rectangle (2.3,2.2);
    		\\foreach \\i in {1,...,30}{
    			\\pgfmathsetmacro{\\cx}{2.1*rnd}
    			\\pgfmathsetmacro{\\cy}{1.84+0.22*rnd}
    			\\pgfmathsetmacro{\\w}{0.06+0.12*rnd}
    			\\pgfmathsetmacro{\\h}{0.04+0.08*rnd}
    			\\pgfmathtruncatemacro{\\c}{max(5,min(95,10+60*rnd))}
    			\\fill[rockDark!\\c!rockLight, opacity=0.85]
    			(\\cx-\\w,\\cy-\\h*0.4) -- (\\cx-\\w*0.2,\\cy+\\h) -- (\\cx+\\w,\\cy+\\h*0.5) -- (\\cx+\\w*0.7,\\cy-\\h) -- cycle;
    		}
    	\\end{scope}
    	\\foreach \\bx/\\by in {2.20/2.60, 2.30/3.00, 2.62/3.22, 2.98/3.28, 3.22/3.00, 3.42/2.72, 3.72/2.42, 3.80/2.15,
    		4.20/2.42, 4.60/2.40, 4.95/2.22, 1.5/2.0, 0.8/2.06, 2.15/2.10}{
    		\\foreach \\i in {1,...,5}{
    			\\pgfmathsetmacro{\\px}{\\bx+(rnd-0.5)*0.22}
    			\\pgfmathsetmacro{\\py}{\\by+(rnd-0.4)*0.18}
    			\\pgfmathsetmacro{\\pr}{0.05+0.06*rnd}
    			\\pgfmathtruncatemacro{\\ta}{20+70*rnd}
    			\\fill[leafDark!\\ta!leafLight] (\\px,\\py) circle (\\pr cm);
    		}
    	}
    	\\foreach \\i in {1,...,90}{
    		\\pgfmathsetmacro{\\fx}{0.2+5.0*rnd}
    		\\pgfmathsetmacro{\\fy}{1.80+0.26*(\\fx-0.2)/5.0-0.07*sin(\\fx*60)+(rnd-0.5)*0.04}
    		\\pgfmathsetmacro{\\fr}{0.06+0.18*rnd}
    		\\fill[white, opacity=0.25+0.3*rnd] (\\fx,\\fy) ellipse (\\fr cm and 0.026cm);
    		\\fill[white, opacity=0.8] (\\fx+0.04*rnd,\\fy-0.004) ellipse (\\fr*0.35 cm and 0.009cm);
    	}
    	\\begin{scope}[shift={(2.93, 3.64)}, scale=0.95]
    		\\fill[black, opacity=0.25] (0,-0.01) ellipse (0.42 and 0.07);
    		\\shade[left color=white, right color=gray!45, draw=gray!60, line width=0.35pt]
    		(-0.20, 0.0) -- (0.20, 0.0) -- (0.16, 0.30) -- (-0.16, 0.30) -- cycle;
    		\\foreach \\wy in {0.05, 0.14, 0.23}{
    			\\fill[blue!30!gray!70!black] (-0.12,\\wy) rectangle (-0.04,\\wy+0.05);
    			\\fill[blue!30!gray!70!black] (0.02,\\wy) rectangle (0.10,\\wy+0.05);
    		}
    		\\fill[white, draw=gray!60, line width=0.4pt] (-0.30,0.30) rectangle (0.30,0.35);
    		\\draw[gray!60, line width=0.4pt] (-0.30,0.43) -- (0.30,0.43);
    		\\foreach \\rx in {-0.30,-0.20,-0.10,0,0.10,0.20,0.30}{\\draw[gray!60, line width=0.3pt] (\\rx,0.35) -- (\\rx,0.43);}
    		\\draw[gray!55!black, line width=0.8pt] (-0.13,0.35) -- (-0.09,0.70) (0.13,0.35) -- (0.09,0.70);
    		\\draw[gray!50!black, line width=0.45pt]
    		(-0.12,0.48) -- (0.12,0.48) (-0.10,0.60) -- (0.10,0.60)
    		(-0.13,0.35) -- (0.12,0.48) (0.13,0.35) -- (-0.12,0.48)
    		(-0.12,0.48) -- (0.10,0.60) (0.12,0.48) -- (-0.10,0.60)
    		(-0.10,0.60) -- (0.09,0.70) (0.10,0.60) -- (-0.09,0.70);
    		\\fill[white, draw=gray!60, line width=0.4pt] (-0.20,0.70) rectangle (0.20,0.75);
    		\\draw[gray!60, line width=0.4pt] (-0.20,0.82) -- (0.20,0.82);
    		\\foreach \\rx in {-0.20,-0.10,0,0.10,0.20}{\\draw[gray!60, line width=0.3pt] (\\rx,0.75) -- (\\rx,0.82);}
    		\\fill[gray!55!black] (-0.06,0.75) rectangle (0.06,0.93);
    		\\begin{scope}[shift={(0.07,1.06)}, rotate=-32]
    			\\fill[gray!60!black] (0,-0.05) ellipse (0.36 and 0.16);
    			\\shade[inner color=white, outer color=gray!60, draw=gray!35, line width=0.6pt]
    			(0,0) ellipse (0.36 and 0.16);
    			\\draw[gray!70!black, line width=0.4pt] (-0.22,0) -- (0.02,0.26) (0.22,0) -- (0.02,0.26) (0,-0.10) -- (0.02,0.26);
    			\\fill[gray!35, draw=gray!70!black, line width=0.3pt] (0.02,0.26) circle (0.03);
    		\\end{scope}
    	\\end{scope}
    	\\begin{scope}[shift={(8.45, 2.44)}, scale=0.90]
    		\\fill[shipBlueDark, opacity=0.35] (1.0,-0.05) ellipse (1.1 and 0.11);
    		\\foreach \\i in {1,...,26}{
    			\\pgfmathsetmacro{\\wk}{-0.10-2.0*rnd}
    			\\pgfmathsetmacro{\\wy}{0.07-0.09*rnd*abs(\\wk)/2+0.02}
    			\\fill[white, opacity=0.22+0.25*rnd] (\\wk,\\wy) ellipse (0.14 and 0.022);
    		}
    		\\fill[white, opacity=0.75]
    		(-0.08,0.08) .. controls (0.45,0.02) and (1.45,0.02) .. (2.10,0.08)
    		.. controls (1.75,0.13) and (0.35,0.13) .. cycle;
    		\\fill[white, opacity=0.7] (2.05,0.08) ellipse (0.20 and 0.05);
    		\\shade[top color=shipBlue, bottom color=shipBlueDark, draw=shipBlueDark, line width=0.4pt]
    		(0.02,0.10) -- (1.82,0.10) -- (2.06,0.42) -- (1.28,0.36) -- (0.06,0.36) -- cycle;
    		\\draw[white, line width=0.9pt] (0.08,0.33) -- (1.28,0.33) -- (2.01,0.39);
    		\\draw[red!75!black, line width=0.8pt] (0.04,0.12) -- (1.78,0.12);
    		\\shade[top color=white, bottom color=gray!20, draw=gray!55, line width=0.35pt]
    		(0.14,0.36) -- (1.68,0.36) -- (1.62,0.60) -- (0.18,0.60) -- cycle;
    		\\foreach \\px in {0.42,0.58,0.74,0.90,1.06,1.22,1.38}{
    			\\fill[shipBlueDark!85!black] (\\px,0.46) rectangle (\\px+0.09,0.53);
    			\\fill[white, opacity=0.35] (\\px+0.01,0.50) rectangle (\\px+0.04,0.53);
    		}
    		\\shade[top color=white, bottom color=gray!18, draw=gray!55, line width=0.35pt]
    		(0.58,0.60) -- (1.52,0.60) -- (1.46,0.86) -- (0.64,0.86) -- cycle;
    		\\fill[cyan!25!black] (0.72,0.70) -- (1.44,0.70) -- (1.42,0.79) -- (0.74,0.79) -- cycle;
    		\\draw[white, opacity=0.5, line width=0.4pt] (0.85,0.71) -- (0.92,0.78) (1.15,0.71) -- (1.22,0.78);
    		\\fill[red!75!black, draw=red!40!black, line width=0.3pt] (0.30,0.60) -- (0.44,0.60) -- (0.48,0.82) -- (0.34,0.82) -- cycle;
    		\\draw[orange!85!red, line width=0.9pt] (0.22,0.60) -- (0.14,0.80) -- (0.32,0.86);
    		\\fill[orange!90!red] (1.55,0.40) rectangle (1.66,0.46);
    		\\draw[gray!35!black, line width=0.65pt] (1.12,0.86) -- (1.12,1.26);
    		\\draw[gray!45!black, line width=0.5pt] (0.98,1.04) -- (1.26,1.04) (1.03,1.16) -- (1.21,1.16);
    		\\fill[white, draw=gray!60] (0.92,0.90) circle (0.045);
    	\\end{scope}
    	\\shade[top color=black!0, bottom color=black, opacity=0.16] (0,0) rectangle (12.4,1.2);
    	\\draw[axis] (A) -- (3.30, 6.35);
    	\\draw[line width=1.45pt, color=axisBlue] (A) -- (3.30, 3.66);
    	\\draw[axis] (2.15, 1.92) -- (0.58, 0.72);
    	\\draw[axis] (B) -- (11.85, 3.12);
    	\\draw[line width=1.05pt, black] (A) -- (B);
    	\\draw[line width=1.05pt, black] (A) -- (M);
    	\\draw[line width=1.05pt, dash pattern=on 5pt off 2pt on 1pt off 2pt, black] (M) -- (B);
    	\\draw[line width=1.05pt, dashed, black] (M) -- (MH);
    	\\pic[draw=black, line width=0.9pt, angle radius=1.18cm] {angle = M--A--B};
    	\\node[anglelbl, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (4.65, 3.48) {$\\beta$};
    	\\coordinate (P) at ($(A)!0.42!(M)$);
    	\\coordinate (PH) at ($(P)+(0.68, 0)$);
    	\\draw[line width=0.95pt, black] (P) -- (PH);
    	\\pic[draw=black, line width=0.9pt, angle radius=0.48cm] {angle = M--P--PH};
    	\\node[anglelbl, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (5.22, 2.98) {$\\alpha$};
    	\\pic[draw=black, line width=0.9pt, angle radius=1.12cm] {angle = MH--M--B};
    	\\node[anglelbl, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (7.68, 2.30) {$\\Delta$};
    	\\node[point] at (A) {};
    	\\node[point] at (B) {};
    	\\node[point] at (M) {};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (3.65, 6.18) {$z$};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (0.52, 0.45) {$x$};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (12.12, 3.00) {$y$};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (2.42, 3.98) {$A$};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (9.32, 3.46) {$B$};
    	\\node[font=\\Large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (6.15, 1.68) {$M$};
    	\\node[font=\\large\\itshape, text=black, fill=white, fill opacity=0.6, text opacity=1, inner sep=1pt] at (10.05, 1.65) {$(Oxy)$};
    \\end{tikzpicture}
    \\end{center}''')
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Trong không gian với hệ trục tọa độ $Oxyz$ (đơn vị trên mỗi trục là mét), mặt phẳng $(Oxy)$ là mặt nước biển, trục $Oz$ hướng thẳng đứng lên trên. Một tuyến phao quan trắc môi trường là đường thẳng $\\Delta$ nằm trên mặt nước, đi qua gốc tọa độ $O$ và điểm $Q(%s; %s; %s)$. Một thiết bị bay không người lái (drone) xuất phát từ trạm $A(%s; %s; %s)$ trên một hòn đảo, bay thẳng xuống lấy mẫu nước biển tại một điểm $M$ trên tuyến phao $\\Delta$, rồi bay thẳng đến điểm $B(%s; %s; %s)$ trên boong một tàu nghiên cứu đang neo đậu để giao mẫu (hình dưới). Coi drone và các vị trí trên như các điểm. Quãng đường bay $AM+MB$ ngắn nhất của drone là bao nhiêu mét (kết quả làm tròn đến hàng đơn vị)?%s'''
                         %(str(qx), str(qy), str(qz),
                           str(ax_val), str(ay_val), str(az_val),
                           str(bx_val), str(by_val), str(bz_val),
                           tikz_code))
    
        # Nội dung lời giải (không dùng phương trình đường thẳng)
        loigiai = ('''Ta có $\\overrightarrow{OQ} = (%s; %s; %s)$ cùng phương với vectơ $\\vec{u} = (%s; %s; 0)$. \\\\
    Vì điểm $M$ thuộc đường thẳng $\\Delta$ đi qua $O$ và $Q$ nên $\\overrightarrow{OM}$ cùng phương với $\\vec{u}$, suy ra tồn tại số thực $t$ sao cho $\\overrightarrow{OM} = t\\vec{u}$, hay $M(%st; %st; 0)$. \\\\
    Khi đó, bình phương độ dài các đoạn thẳng $AM$ và $MB$ là: \\\\
    $AM^2 = (%st - %s)^2 + (%st - %s)^2 + (0 - %s)^2 = %st^2 - %st + %s = %s(t - %s)^2 + %s$. \\\\
    $MB^2 = (%st - %s)^2 + (%st - %s)^2 + (0 - %s)^2 = %st^2 - %st + %s = %s(t - %s)^2 + %s$. \\\\
    Suy ra: \\\\
    $AM = \\sqrt{\\left(%st - %s\\right)^2 + \\left(%s\\right)^2}$ và $MB = \\sqrt{\\left(%st - %s\\right)^2 + \\left(%s\\right)^2}$. \\\\
    Xét trong mặt phẳng tọa độ $Oxy$, điểm $P(%st; 0)$ nằm trên trục hoành, cùng với hai điểm $C(%s; %s)$ và $D(%s; -%s)$ (với $y_C > 0$, $y_D < 0$). \\\\
    Khi đó: \\\\
    $AM + MB = PC + PD \\ge CD$. \\\\
    Dấu bằng xảy ra khi ba điểm $C, P, D$ thẳng hàng (tức là $P$ là giao điểm của đoạn thẳng $CD$ với trục hoành, luôn tồn tại vì $C$ và $D$ nằm ở hai phía khác nhau của trục hoành). \\\\
    Do đó giá trị nhỏ nhất của $AM + MB$ là: \\\\
    $CD = \\sqrt{(%s - %s)^2 + \\left(%s + %s\\right)^2} = \\sqrt{%s^2 + \\left(%s + %s\\right)^2} \\approx %s$ (m). \\\\
    Vậy quãng đường bay ngắn nhất của drone xấp xỉ $%s$ m.'''
                   %(str(qx), str(qy), str(qz),
                     str(u1), str(u2),
                     str(u1), str(u2),
                     str(u1), str(ax_val), str(u2), str(ay_val), str(az_val),
                     str(d_vec_sq), str(bA_coeff), str(cA_coeff),
                     str(d_vec_sq), str(tA), str(dA_sq),
                     str(u1), str(bx_val), str(u2), str(by_val), str(bz_val),
                     str(d_vec_sq), str(bB_coeff), str(cB_coeff),
                     str(d_vec_sq), str(tB), str(dB_sq),
                     str(d_vec), str(d_vec * tA), latex(dA_sym),
                     str(d_vec), str(d_vec * tB), latex(dB_sym),
                     str(d_vec),
                     str(d_vec * tA), latex(dA_sym),
                     str(d_vec * tB), latex(dB_sym),
                     str(d_vec * tB), str(d_vec * tA),
                     latex(dA_sym), latex(dB_sym),
                     str(HA_HB), latex(dA_sym), latex(dB_sym),
                     str(kq_str), str(kq_str)))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' %(str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')
    
    return content
