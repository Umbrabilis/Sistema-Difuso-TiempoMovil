"""
Sistema de Lógica Difusa — Evaluación de Uso Problemático de Apps Móviles
"""

import tkinter as tk
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


#  MOTOR DE LÓGICA DIFUSA
class SistemaDifuso:
    def __init__(self):
        self._variables()
        self._conjuntos()
        self._reglas()
        self.sim = ctrl.ControlSystemSimulation(ctrl.ControlSystem(self.reglas))

    def _variables(self):
        self.horas      = ctrl.Antecedent(np.arange(0, 25,  0.1), 'horas')
        self.frecuencia = ctrl.Antecedent(np.arange(0, 101, 1),   'frecuencia')
        self.nocturno   = ctrl.Antecedent(np.arange(0, 8,   0.1), 'nocturno')
        self.nivel      = ctrl.Consequent(np.arange(0, 101, 1),   'nivel')

    def _conjuntos(self):
        self.horas['bajo']     = fuzz.trimf(self.horas.universe, [0,  0,  2])
        self.horas['moderado'] = fuzz.trimf(self.horas.universe, [1,  3,  5])
        self.horas['alto']     = fuzz.trimf(self.horas.universe, [4,  7,  10])
        self.horas['excesivo'] = fuzz.trimf(self.horas.universe, [8,  16, 24])

        self.frecuencia['baja']     = fuzz.trimf(self.frecuencia.universe, [0,  0,  10])
        self.frecuencia['media']    = fuzz.trimf(self.frecuencia.universe, [8,  16, 25])
        self.frecuencia['alta']     = fuzz.trimf(self.frecuencia.universe, [20, 35, 50])
        self.frecuencia['muy_alta'] = fuzz.trimf(self.frecuencia.universe, [40, 70, 100])

        self.nocturno['ninguno']  = fuzz.trimf(self.nocturno.universe, [0,   0,   0.5])
        self.nocturno['leve']     = fuzz.trimf(self.nocturno.universe, [0.3, 1,   2])
        self.nocturno['moderado'] = fuzz.trimf(self.nocturno.universe, [1.5, 2.5, 4])
        self.nocturno['severo']   = fuzz.trimf(self.nocturno.universe, [3,   5,   7])

        self.nivel['saludable']    = fuzz.trimf(self.nivel.universe, [0,  0,  25])
        self.nivel['moderado']     = fuzz.trimf(self.nivel.universe, [15, 35, 50])
        self.nivel['problemático'] = fuzz.trimf(self.nivel.universe, [40, 60, 80])
        self.nivel['adictivo']     = fuzz.trimf(self.nivel.universe, [70, 85, 100])

    def _reglas(self):
        h, f, n, v = self.horas, self.frecuencia, self.nocturno, self.nivel
        self.reglas = [
            # Saludable
            ctrl.Rule(h['bajo']     & f['baja']  & n['ninguno'],  v['saludable']),
            ctrl.Rule(h['bajo']     & f['baja']  & n['leve'],     v['saludable']),
            ctrl.Rule(h['moderado'] & f['baja']  & n['ninguno'],  v['saludable']),
            # Moderado
            ctrl.Rule(h['moderado'] & f['media'] & n['ninguno'],  v['moderado']),
            ctrl.Rule(h['moderado'] & f['media'] & n['leve'],     v['moderado']),
            ctrl.Rule(h['bajo']     & f['media'] & n['leve'],     v['moderado']),
            ctrl.Rule(h['alto']     & f['baja']  & n['ninguno'],  v['moderado']),
            ctrl.Rule(h['alto']     & f['baja']  & n['leve'],     v['moderado']),
            # Problemático
            ctrl.Rule(h['alto']     & f['media']    & n['moderado'], v['problemático']),
            ctrl.Rule(h['alto']     & f['alta']     & n['leve'],     v['problemático']),
            ctrl.Rule(h['alto']     & f['alta']     & n['moderado'], v['problemático']),
            ctrl.Rule(h['moderado'] & f['muy_alta'] & n['moderado'], v['problemático']),
            ctrl.Rule(h['excesivo'] & f['media']    & n['leve'],     v['problemático']),
            ctrl.Rule(h['excesivo'] & f['alta']     & n['leve'],     v['problemático']),
            # Adictivo
            ctrl.Rule(h['excesivo'] & f['alta']     & n['moderado'], v['adictivo']),
            ctrl.Rule(h['excesivo'] & f['alta']     & n['severo'],   v['adictivo']),
            ctrl.Rule(h['excesivo'] & f['muy_alta'] & n['moderado'], v['adictivo']),
            ctrl.Rule(h['excesivo'] & f['muy_alta'] & n['severo'],   v['adictivo']),
            ctrl.Rule(h['alto']     & f['muy_alta'] & n['moderado'], v['adictivo']),
            ctrl.Rule(h['alto']     & f['muy_alta'] & n['severo'],   v['adictivo']),
            ctrl.Rule(f['muy_alta'] & n['severo'],                   v['adictivo']),
            ctrl.Rule(h['excesivo'] & n['severo'],                   v['adictivo']),
        ]

    def evaluar(self, horas, frecuencia, nocturno):
        self.sim.input['horas']      = float(horas)
        self.sim.input['frecuencia'] = float(frecuencia)
        self.sim.input['nocturno']   = float(nocturno)
        self.sim.compute()
        return self.sim.output['nivel']

    @staticmethod
    def interpretar(valor):
        if valor <= 25:
            return "SALUDABLE",    "#4CAF82", "#0f2d1e", "Uso equilibrado. ¡Sigue así!"
        elif valor <= 50:
            return "MODERADO",     "#F5A623", "#2d1f08", "Uso controlado. Considera establecer límites."
        elif valor <= 75:
            return "PROBLEMÁTICO", "#E05C5C", "#2d0f0f", "Uso problemático. Reduce el tiempo en pantalla."
        else:
            return "ADICTIVO",     "#C0392B", "#200808", "Uso severo. Se recomienda buscar ayuda profesional."


#  COMPONENTES UI
class RoundedFrame(tk.Canvas):
    def __init__(self, parent, radius=14, bg_inner="#1A1A2E",
                 border_color="#2A2A4E", **kwargs):
        super().__init__(parent, highlightthickness=0,
                         bg=parent.cget("bg"), **kwargs)
        self.r = radius
        self.bg_inner = bg_inner
        self.border_color = border_color
        self.inner = tk.Frame(self, bg=bg_inner)
        self.create_window(0, 0, anchor="nw", window=self.inner, tags="win")
        self.bind("<Configure>", self._draw)

    def _draw(self, e=None):
        w, h = self.winfo_width(), self.winfo_height()
        self.delete("shape")
        pts = [self.r,0, w-self.r,0, w,0, w,self.r,
               w,h-self.r, w,h, w-self.r,h, self.r,h,
               0,h, 0,h-self.r, 0,self.r, 0,0]
        self.create_polygon(pts, smooth=True, fill=self.bg_inner,
                            outline=self.border_color, width=1, tags="shape")
        self.itemconfig("win", width=w, height=h)
        self.tag_lower("shape")


class SliderCard(tk.Frame):
    def __init__(self, parent, label, desde, hasta, inicial,
                 unidad, color, comando, **kwargs):
        super().__init__(parent, bg=parent.cget("bg"), **kwargs)
        self.unidad  = unidad
        self.color   = color
        self.comando = comando

        top = tk.Frame(self, bg=self.cget("bg"))
        top.pack(fill="x", pady=(0, 4))
        tk.Frame(top, bg=color, width=3, height=16).pack(side="left", padx=(0, 8))
        tk.Label(top, text=label, font=("Segoe UI", 9, "bold"),
                 bg=self.cget("bg"), fg="#B0A8C8").pack(side="left")
        self.val_lbl = tk.Label(top, text=f"{inicial}{unidad}",
                                font=("Consolas", 9),
                                bg=self.cget("bg"), fg=color)
        self.val_lbl.pack(side="right")

        self.var = tk.DoubleVar(value=inicial)
        tk.Scale(self, variable=self.var,
                 from_=desde, to=hasta,
                 orient="horizontal", resolution=0.1,
                 bg=self.cget("bg"), fg=color,
                 troughcolor="#2A2A3E", activebackground=color,
                 highlightthickness=0, bd=0, sliderrelief="flat",
                 sliderlength=18, width=8,
                 command=self._on_change,
                 showvalue=False).pack(fill="x")

        rng = tk.Frame(self, bg=self.cget("bg"))
        rng.pack(fill="x")
        tk.Label(rng, text=str(int(desde)), font=("Consolas", 7),
                 bg=self.cget("bg"), fg="#555570").pack(side="left")
        tk.Label(rng, text=str(int(hasta)), font=("Consolas", 7),
                 bg=self.cget("bg"), fg="#555570").pack(side="right")

    def _on_change(self, val):
        self.val_lbl.config(text=f"{float(val):.1f}{self.unidad}")
        self.comando()

    def get(self):
        return self.var.get()

    def reset(self, val):
        self.var.set(val)
        self.val_lbl.config(text=f"{float(val):.1f}{self.unidad}")


#  APLICACIÓN PRINCIPAL
class App(tk.Tk):
    BG     = "#0D0D1A"
    PANEL  = "#14142A"
    CARD   = "#1A1A2E"
    BORDER = "#2A2A4E"
    GOLD   = "#C9A84C"
    DIM    = "#555570"
    CYAN   = "#5BC8C8"
    ORANGE = "#F5A040"
    PINK   = "#C86090"

    def __init__(self):
        super().__init__()
        self.title("Evaluador de Uso Móvil — Lógica Difusa")
        self.geometry("820x540")
        self.minsize(740, 480)
        self.configure(bg=self.BG)
        self.motor = SistemaDifuso()
        self._build()

    def _build(self):
        tk.Frame(self, bg=self.GOLD, height=3).pack(fill="x")
        header = tk.Frame(self, bg=self.PANEL, height=58)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="EVALUADOR DE USO PROBLEMÁTICO DE APPS MÓVILES",
                 font=("Segoe UI", 12, "bold"),
                 bg=self.PANEL, fg=self.GOLD).place(relx=0.5, rely=0.5, anchor="center")
        tk.Frame(self, bg=self.BORDER, height=1).pack(fill="x")

        body = tk.Frame(self, bg=self.BG)
        body.pack(fill="both", expand=True, padx=16, pady=16)

        left = tk.Frame(body, bg=self.BG)
        left.pack(side="left", fill="y", padx=(0, 14))

        tk.Label(left, text="Variables de Entrada",
                 font=("Segoe UI", 9, "bold"),
                 bg=self.BG, fg=self.DIM).pack(anchor="w", pady=(0, 10))

        sliders_rf = RoundedFrame(left, radius=14, bg_inner=self.CARD,
                                  border_color=self.BORDER, width=320, height=320)
        sliders_rf.pack()
        inner = sliders_rf.inner
        inner.configure(bg=self.CARD)

        self.s_horas = SliderCard(inner, "Horas de uso diario",
                                  0, 24, 4, " h", self.CYAN, self._evaluar)
        self.s_horas.pack(fill="x", padx=16, pady=(16, 10))
        tk.Frame(inner, bg=self.BORDER, height=1).pack(fill="x", padx=16)

        self.s_frec = SliderCard(inner, "Aperturas por día",
                                 0, 100, 20, " veces", self.ORANGE, self._evaluar)
        self.s_frec.pack(fill="x", padx=16, pady=(10, 10))
        tk.Frame(inner, bg=self.BORDER, height=1).pack(fill="x", padx=16)

        self.s_noct = SliderCard(inner, "Uso nocturno (11pm–6am)",
                                 0, 7, 1, " h", self.PINK, self._evaluar)
        self.s_noct.pack(fill="x", padx=16, pady=(10, 16))

        tk.Button(left, text="↺  Resetear", command=self._resetear,
                  bg=self.CARD, fg=self.DIM, font=("Segoe UI", 9),
                  relief="flat", bd=0, pady=7, cursor="hand2",
                  activebackground=self.BORDER).pack(fill="x", pady=(10, 0))

        right = tk.Frame(body, bg=self.BG)
        right.pack(side="left", fill="both", expand=True)

        tk.Label(right, text="Resultado", font=("Segoe UI", 9, "bold"),
                 bg=self.BG, fg=self.DIM).pack(anchor="w", pady=(0, 10))

        self._rf = RoundedFrame(right, radius=14, bg_inner=self.CARD,
                                border_color=self.BORDER)
        self._rf.pack(fill="both", expand=True)
        ri = self._rf.inner
        ri.configure(bg=self.CARD)

        self.lbl_valor = tk.Label(ri, text="0", font=("Segoe UI", 52, "bold"),
                                  bg=self.CARD, fg=self.CYAN)
        self.lbl_valor.pack(pady=(24, 0))

        self.lbl_de100 = tk.Label(ri, text="/ 100", font=("Segoe UI", 11),
                                  bg=self.CARD, fg=self.DIM)
        self.lbl_de100.pack()

        bar_wrap = tk.Frame(ri, bg=self.CARD)
        bar_wrap.pack(fill="x", padx=24, pady=(16, 8))
        self.bar = tk.Canvas(bar_wrap, height=18, bg="#111122", highlightthickness=0)
        self.bar.pack(fill="x")

        self.lbl_cat = tk.Label(ri, text="SALUDABLE", font=("Segoe UI", 16, "bold"),
                                bg=self.CARD, fg="#4CAF82")
        self.lbl_cat.pack(pady=(4, 0))

        self.lbl_desc = tk.Label(ri, text="", font=("Segoe UI", 9),
                                 bg=self.CARD, fg=self.DIM,
                                 wraplength=240, justify="center")
        self.lbl_desc.pack(pady=(6, 24))

        tk.Frame(self, bg=self.BORDER, height=1).pack(fill="x")
        footer = tk.Frame(self, bg=self.PANEL, height=26)
        footer.pack(fill="x")
        footer.pack_propagate(False)
        tk.Label(footer,
                 text="  Motor: scikit-fuzzy  |  Variables: 3 entradas, 1 salida  |  Reglas: 22",
                 font=("Consolas", 7), bg=self.PANEL, fg=self.DIM).pack(side="left", padx=8)

        self._evaluar()

    def _evaluar(self):
        try:
            valor = self.motor.evaluar(
                self.s_horas.get(), self.s_frec.get(), self.s_noct.get()
            )
        except Exception:
            valor = 0.0

        cat, color, bg_color, desc = self.motor.interpretar(valor)

        self._rf.bg_inner     = bg_color
        self._rf.border_color = color
        self._rf._draw()
        self._rf.inner.configure(bg=bg_color)

        for w in (self.lbl_valor, self.lbl_de100, self.lbl_cat, self.lbl_desc):
            try:
                w.configure(bg=bg_color)
            except Exception:
                pass

        self.lbl_valor.configure(text=f"{valor:.0f}", fg=color)
        self.lbl_cat.configure(text=cat, fg=color)
        self.lbl_desc.configure(text=desc, fg="#aaaaaa")

        self.bar.update_idletasks()
        W = self.bar.winfo_width()
        self.bar.delete("all")
        self.bar.configure(bg="#111122")
        fill_w = max(4, int(W * valor / 100))
        self.bar.create_rectangle(0, 0, W, 18, fill="#111122", outline="")
        self.bar.create_rectangle(0, 0, fill_w, 18, fill=color, outline="")
        for pct in (25, 50, 75):
            x = int(W * pct / 100)
            self.bar.create_line(x, 0, x, 18, fill="#0D0D1A", width=2)

    def _resetear(self):
        self.s_horas.reset(4)
        self.s_frec.reset(20)
        self.s_noct.reset(1)
        self._evaluar()


if __name__ == "__main__":
    App().mainloop()