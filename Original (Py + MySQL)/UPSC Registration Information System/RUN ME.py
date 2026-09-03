import pickle as P
with open('DB.dat','wb') as File:
    UPSC_REG_SYS = {'DB':['*Host*'.encode(),'*User*'.encode(),'*Password*'.encode()],
                    'MAIL':['*G-MAil ID*'.encode(),'*Password*'.encode()]}
    P.dump(UPSC_REG_SYS,File)
