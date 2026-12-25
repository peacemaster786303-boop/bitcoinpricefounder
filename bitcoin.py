import requests
import sys

try :
    n = sys.argv[1]
    n = int(n)
    n = float(n)
    if n <1 :
        print("number of bitcoins is Invalid . ")
        sys.exit()
except (IndexError,ValueError,KeyError) :
    print("you are entring data wrong ! try as 'python { filename.py } {number of coins in ints} {Your api key if you have }'")
    sys.exit()
try :
    apikey = sys.argv[2]

except (IndexError,ValueError,KeyError) :
    print("you are entring data wrong ! try as 'python { filename.py } {number of coins in ints} {Your api key if you have }'")
    sys.exit()
try :
    cuu = sys.argv[3]
    crep = requests.get("https://open.er-api.com/v6/latest/USD",timeout=10)
    crep = crep.json()
    rates = crep["rates"]
    fc = rates[cuu]


except (IndexError , ValueError,KeyError):
    print("Enter a valid Currency !")
    sys.exit()

try :

    response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey="+apikey,timeout=10)
    response.raise_for_status()
    d1 = response.json()
    d2 = d1["data"]
    d3 = d2["priceUsd"]
    up = float(d3)
    pusd = n*up
    ff = pusd*fc


    if n == 1 :
        print("................................................................\n\n")
        print(f"updated rate for {n} bitcoin is {ff:,.4f} {cuu}")
        print("................................................................\n\n")
    else :
        print("................................................................\n\n")
        print(f"updated rate for {n} bitcoins is {ff:,.4f} {cuu}")
        print("................................................................\n\n")
except requests.RequestException as status :
    print(f"it looks like server is down or your connection is down , the response status code is {status}")
    sys.exit()

print ("......................................................................................")
print("if it was usefull dont forget to comment and if it was not then make sure to report issue to us ...")
