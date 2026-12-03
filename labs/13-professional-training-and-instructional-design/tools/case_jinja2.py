from jinja2 import Template
t=Template("{{client}} refresher: {% for o in outcomes %}[{{loop.index}}] {{o}} {% endfor %}")
print(t.render(client="Plant A", outcomes=["Isolate power","Tag the switch"]))
