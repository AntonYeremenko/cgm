import matplotlib.pyplot as plt

x = []
y = []
vals = open('DS2.txt','r').read().split('\n')
for el in vals:
    spl = el.split(' ')
    if len(spl) == 2:
        x.append(spl[0])
        y.append(spl[1])

plt.figure(figsize=(96,54))
plt.plot(x,y)
plt.savefig('out.png')
