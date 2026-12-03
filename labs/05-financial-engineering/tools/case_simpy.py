import simpy, random
random.seed(4); waits=[]
env = simpy.Environment(); desk = simpy.Resource(env,1)
def person():
    t=env.now
    with desk.request() as r:
        yield r; waits.append(env.now-t); yield env.timeout(random.expovariate(1/4))
def arrive():
    for _ in range(200):
        env.process(person()); yield env.timeout(random.expovariate(1/5))
env.process(arrive()); env.run()
print(round(sum(waits)/len(waits),1), "minutes")
