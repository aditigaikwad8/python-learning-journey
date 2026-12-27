'''
WAF to convert USD to INR.
1 USD --> 92.86 INR

'''

def converter(USD_value):
    INR_value = USD_value * 92.86
    print(USD_value,"USD = ",INR_value,"INR")

converter(100)