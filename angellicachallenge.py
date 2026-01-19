import csv

def computePolkadotScore(loc):
    NumPolkadotsOutside = 0
    NumPolkadotsInside = 0
    F = open(loc,'r')
    CF = csv.reader(F,delimiter='%',)
    pupil ="         ,'         ' - , ,()' /\\    ',          (),'¯ ,'   `¸`;"
    lips="              ' -, ~            ~~~~~~' ' ` ,-'"
    numpupil=pupil.count('(') + pupil.count(')')
    lip='~~~~~~'
    lipstartc = lips.find(lip)
    lipendc = lipstartc + len(lip)-1
    for lines in CF:
        ii = 0
        if(len(lines)!=0):
            lines1 = lines[0]
            for polka in lines1:
                if polka == 'O':
                    if(ii >= lipstartc and ii <= lipendc):
                        NumPolkadotsInside=NumPolkadotsInside+1
                    else:
                        NumPolkadotsOutside=NumPolkadotsOutside+1


                ii=ii+1
    print(f'NumPolkadotsInside______{NumPolkadotsInside}\n')
    print(f'NumPolkadotsOutside______{NumPolkadotsOutside}\n')
    print(f'numpupil________{numpupil}\n')
    print(f'lipstartc_______{lipstartc}\n')
    print(f'lipendc________{lipendc}\n')
    FinalScore = NumPolkadotsOutside + (NumPolkadotsInside) * (numpupil)
    return FinalScore
print(f'FinalScore______{computePolkadotScore("Angellica.txt")}\n')