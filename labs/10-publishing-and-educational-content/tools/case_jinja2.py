from jinja2 import Environment, StrictUndefined
t=Environment(undefined=StrictUndefined).from_string("Dear {{name}}, Rs {{due}} is due.")
print(t.render(name="Ravi", due=9000))
try: t.render(name="Asha")
except Exception as e: print(type(e).__name__)
