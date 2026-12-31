from rodar import igual, ultimo_json

assert igual(3.0, "3") and not igual(3.0, 3.2) and not igual(3.0, None) and igual(9562, "RFC 9562")
assert igual("drawing_view", "Shape.drawing_view()") and igual("blkrefs", "ezdxf.blkrefs")
assert igual(True, True) and not igual(True, "true") and not igual(False, 0)
assert igual("1.3.5", "v1.3.5") and not igual("1.3.5", "1.4.5")
assert ultimo_json('x {"a": 1} y {"a": 2}') == {"a": 2} and ultimo_json("nada") == {}
print("corretor ok")
