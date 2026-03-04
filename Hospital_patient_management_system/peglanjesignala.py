def ucitavanjeSignala(ekgFajl):
    file = open(ekgFajl, 'r')
    signal = {'x': [], 'y':[]}
    for line in file:
        x = line.strip("\n").split(':')[0].strip(' ')
        y = line.strip("\n").split(':')[1].strip(' ')

        signal['x'].append(float(x))
        signal['y'].append(float(y))
    return signal

def filtriranjeSignala(ekgFajl):
    signal = ucitavanjeSignala(ekgFajl)
    y = []
    import matplotlib.pyplot as plt
    for i in range(len(signal['y'])):
        #print(str(len(signal['y'])))
        #print(str(i))
        srednjaVrednost = sum(signal['y'][i:i+4]) / 5.0
        y.append(srednjaVrednost)
    x = signal['x']
    plt.plot(x, y)
    plt.show()