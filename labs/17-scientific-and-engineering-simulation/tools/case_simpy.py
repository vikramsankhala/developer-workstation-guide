import simpy
env=simpy.Environment(); w=simpy.Resource(env,1); done=[]
def tray(i):
    yield env.timeout(i*0.5)
    with w.request() as q:
        yield q; yield env.timeout(0.7); done.append(env.now)
for i in range(120): env.process(tray(i))
env.run(); print(round(max(done),1), "min")
