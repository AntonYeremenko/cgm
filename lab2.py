import matplotlib.pyplot as plt

x = []
y = []
vals = open('DS2.txt','r').read().split('\n')
for el in vals:
    spl = el.split(' ')
    if len(spl) == 2:
        x.append(spl[0])
        y.append(spl[1])

f = plt.figure()
f.set_figwidth(960)
f.set_figheight(540)
plt.plot(x,y)
plt.show()
