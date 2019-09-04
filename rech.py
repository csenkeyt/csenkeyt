#!/usr/bin/env python

import cx_Oracle, unittest, sys, os, random, datetime
from datetime import datetime

def makeOracleConnection(dbName):
    connection = None
    cursor = None
    connection = cx_Oracle.Connection('PPRMGR', 'absynth', 'PPR'+dbName)
    print connection
    cursor = connection.cursor()
    return cursor, connection
    
def randomString(numberOfChars):
    returnString = ''
    if numberOfChars > 3:
        returnString = 'PY_'
        for i in range(3, numberOfChars):
            returnString = returnString.__add__(chr(random.randrange(65,90)))
    else:
        for i in range(0, numberOfChars):
            returnString = returnString.__add__(chr(random.randrange(65,90)))
    return returnString
   

def uploadWithVoucher2(MSISDN, price = '5000', portNumber= '1941'):
    cursor, connection = makeOracleConnection(dataBaseSet)
    posId = randomString(16)
    serialNumber = randomString(9)
    posNumber = randomString(8)
    now = datetime.now()
    dateTime=now.strftime('%Y%m%d%H%M%S')
    balanceType = 2
    parameters = [
        MSISDN,
        datetime.now().strftime('%Y%m%d%H%M%S'),
        posId,
        posNumber,
        serialNumber,
        price,
        portNumber,
        balanceType
    ]
    print('Port: %s'%portNumber)
    print('BalanceType: %s'%balanceType )
    retValue = int(cursor.callfunc('VVOUCHER.TOLT', cx_Oracle.NUMBER, parameters))
    print('VVOUCHER.TOLT, %s'%parameters)
    connection.commit()
    connection.close()
    return retValue
    
if (len(sys.argv)!=5):
    print 'Usage : python rech.py MSISDN Cimlet Port T1-3'
    sys.exit(1)
dataBaseSet=str(sys.argv[4])
upload = uploadWithVoucher2(MSISDN=str(sys.argv[1]), price =str(sys.argv[2]),portNumber=str(sys.argv[3]))
print 'Upload return:',upload






        
        
    
        