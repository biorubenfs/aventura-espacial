"""Ayuda para escribir escenas de Godot (.tscn) desde Python.

Sirve para crear la primera versión de un escenario (capas, sprites, puntos calientes,
suelo y entradas). Después la escena se retoca en el editor de Godot: no volver a generar
una escena que ya se haya editado a mano, o se perderán los cambios.

Uso típico (ver tools/escenas/*.py):
    e = Escena("Maquinas", "res://scripts/parte1/maquinas.gd")
    e.sprite("Pared", "parte1/pared_maquinas", (960, 540))
    e.spot("Caja", (1010, 850), ("rect", 200, 130), "../../Profundidad/Caja", (930, 945), 1)
    e.save("scenes/parte1/maquinas.tscn")
"""

ART = "res://assets/art/"


def V(x, y):
    return f"Vector2({x}, {y})"


def C(r, g, b, a=1):
    return f"Color({r}, {g}, {b}, {a})"


class Escena:
    def __init__(self, root, script, root_type="Node2D"):
        self.ext = []
        self.subs = []
        self.nodes = []
        self._sub_n = 0
        self.node(root, root_type, None, script=self.res("Script", script))
        self.grime_id = None
        self.add_id = None

    # ---------------------------------------------------------- recursos
    def res(self, kind, path):
        for i, (k, p) in enumerate(self.ext):
            if p == path:
                return f'ExtResource("{i + 1}")'
        self.ext.append((kind, path))
        return f'ExtResource("{len(self.ext)}")'

    def tex(self, name):
        return self.res("Texture2D", ART + name + ".svg")

    def sub(self, kind, **props):
        self._sub_n += 1
        sid = f"s{self._sub_n}"
        lines = [f'[sub_resource type="{kind}" id="{sid}"]'] + [f"{k} = {v}" for k, v in props.items()]
        self.subs.append("\n".join(lines))
        return f'SubResource("{sid}")'

    def grime(self):
        """Material de suciedad (shaders/grime.gdshader), compartido."""
        if self.grime_id is None:
            noise = self.sub("FastNoiseLite", noise_type=1, frequency=0.012, fractal_octaves=4)
            ntex = self.sub("NoiseTexture2D", width=512, height=512, seamless="true", noise=noise)
            self.grime_id = self.sub("ShaderMaterial", shader=self.res("Shader", "res://shaders/grime.gdshader"),
                                     **{"shader_parameter/noise_tex": ntex})
        return self.grime_id

    def additive(self):
        if self.add_id is None:
            self.add_id = self.sub("CanvasItemMaterial", blend_mode=1)
        return self.add_id

    # ------------------------------------------------------------ nodos
    def node(self, name, typ, parent=".", **props):
        p = "" if parent is None else f' parent="{parent}"'
        lines = [f'[node name="{name}" type="{typ}"{p}]']
        for k, v in props.items():
            if k == "unique":
                if v:
                    lines.append("unique_name_in_owner = true")
                continue
            lines.append(f"{k} = {v}")
        self.nodes.append("\n".join(lines))

    def inst(self, name, scene, parent=".", **props):
        lines = [f'[node name="{name}" parent="{parent}" instance={self.res("PackedScene", scene)}]']
        for k, v in props.items():
            if k == "unique":
                if v:
                    lines.append("unique_name_in_owner = true")
                continue
            lines.append(f"{k} = {v}")
        self.nodes.append("\n".join(lines))

    def sprite(self, name, art, pos, parent=".", origin=None, **props):
        """Sprite2D. origin=(ox, oy): punto del lienzo que cae en pos (por defecto, el centro)."""
        p = {"position": V(*pos), "texture": self.tex(art)}
        if origin is not None:
            p["centered"] = "false"
            p["offset"] = V(-origin[0], -origin[1])
        p.update(props)
        self.node(name, "Sprite2D", parent, **p)

    def spot(self, name, pos, shape, highlight, stand=None, facing=1, parent="Puntos", **extra):
        """Hotspot. shape: ("rect", w, h) o ("circle", r). stand: punto del mundo donde esperar."""
        props = {"position": V(*pos), "script": self.res("Script", "res://scripts/componentes/hotspot.gd"),
                 "highlight": f'NodePath("{highlight}")', "facing": str(facing)}
        if stand:
            props["stand"] = 'NodePath("Espera")'
        props.update(extra)
        self.node(name, "Area2D", parent, **props)
        if shape[0] == "rect":
            sh = self.sub("RectangleShape2D", size=V(shape[1], shape[2]))
        else:
            sh = self.sub("CircleShape2D", radius=shape[1])
        self.node("Forma", "CollisionShape2D", f"{parent}/{name}", shape=sh)
        if stand:
            self.node("Espera", "Marker2D", f"{parent}/{name}", position=V(stand[0] - pos[0], stand[1] - pos[1]))

    def walk_area(self, points):
        flat = ", ".join(f"{x}, {y}" for x, y in points)
        self.node("WalkArea", "Polygon2D", unique=True, color=C(0.2, 1, 0.4, 0.25),
                  polygon=f"PackedVector2Array({flat})")

    def entries(self, entries):
        """entries: {nombre: ((x, y), mirada)}; mirada -1 = hacia la izquierda."""
        self.node("Entradas", "Node2D", unique=True)
        for n, (pos, face) in entries.items():
            props = {"position": V(*pos)}
            if face < 0:
                props["scale"] = V(-1, 1)
            self.node(n, "Marker2D", "Entradas", **props)

    def save(self, path):
        out = [f"[gd_scene load_steps={len(self.ext) + len(self.subs) + 1} format=3]", ""]
        for i, (t, p) in enumerate(self.ext):
            out.append(f'[ext_resource type="{t}" path="{p}" id="{i + 1}"]')
        out.append("")
        out += [s + "\n" for s in self.subs]
        out += [n + "\n" for n in self.nodes]
        with open(path, "w") as f:
            f.write("\n".join(out))
        print(path, len(self.ext), "recursos,", len(self.nodes), "nodos")


# suelo estándar de las salas de la nave
SUELO_NAVE = [(200, 880), (1740, 880), (1800, 1010), (150, 1010)]
