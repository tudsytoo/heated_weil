from pathlib import Path
p=Path('Paper-IVd.tex')
s=p.read_text().split(r'\end{document}')[0]
s=s.replace(r'Fix $0<\delta<1/2$ and a real height',r'Fix $0\le\eta<\delta<1/2$, put $\Delta=\delta-\eta$, and choose a real height')
s=s.replace(r'128W/\delta',r'128W/\Delta').replace(r'\sqrt{\delta/2}',r'\sqrt{\Delta/2}').replace(r'W e^{\delta n/4}',r'W(1-\eta)^{-n}').replace(r'x>1-e^{-\delta/4}$ and $|\gamma-\tau|<1',r'x>\eta$ and $|\gamma-\tau|<1-\eta')
s=s.replace(r'\sqrt{2\delta}',r'\sqrt{2\Delta}').replace('at fixed displacement','at fixed slack').replace('for fixed $\\delta$, with a large exponent','for fixed $\\Delta$, with a large exponent')
s=s.replace(r'R^{-2}\le (1-\delta)^2+\delta/2\le1-\delta,\qquad'+'\n'+r' R\ge e^{\delta/2}.',r'R^{-2}\le (1-\delta)^2+\Delta/2\le(1-\delta+\Delta/2)^2,\qquad'+'\n'+r' \frac{1}{R(1-\eta)}\le1-\Delta/2.')
s=s.replace(r'(e^{-\delta n/4}+4e^{-\delta n/2})',r'5(1-\Delta/2)^n').replace(r'24W/\delta',r'20W/\Delta').replace(r'\delta<1/2$ and $N\ge128W/\Delta',r'\Delta<1/2$ and $N\ge128W/\Delta')
s=s.replace(r'|a_z|\le e^{\delta/4}',r'|a_z|\le(1-\eta)^{-1}').replace(r'(W/5) e^{\delta(n-2)/4}',r'(W/5)(1-\eta)^{2-n}').replace(r'|1+i\tau-z|<e^{-\delta/4}',r'|1+i\tau-z|<1-\eta')
s=s.replace(r'$O(e^{-N})$. Use $u^{n-1}/(n-1)!\le 4^{n-1} e^{u/4}$ in the first term and apply it to $2u$ in the second. Sum the resulting tails with Kim--Sarnak. For the first term the exponential saving before absorbing a polynomial is $12(1/4-7/64)-\log 4$, which is positive but less than one. To obtain the stated stronger error, use instead',r'$O(e^{-N})$. Apply Kim--Sarnak and')
s=s.replace('The coefficient order grows',r'For $\eta=0$ the threshold is constant in $n$. The coefficient order grows')
p.write_text(s)
