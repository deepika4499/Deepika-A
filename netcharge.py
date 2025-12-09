# Python3.6  
# Coding: utf-8  

# Store the human preproinsulin sequence in a variable called preproinsulin:
preproInsulin = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"

# Store the remaining sequence elements of human insulin in variables:
lsInsulin = "malwmrllpllallalwgpdpaaa"
bInsulin = "fvnqhlcgshlvealylvcgergffytpkt"
aInsulin = "giveqcctsicslyqlenycn"
cInsulin = "rreaedlqvgqvelgggpgagslqplalegslqkr"

# Combine B- and A-chain to form mature insulin
insulin = bInsulin + aInsulin

# pKa values dictionary
pKR = {
    'y': 10.07,
    'c': 8.18,
    'k': 10.53,
    'h': 6.00,
    'r': 12.48,
    'd': 3.65,
    'e': 4.25
}

# Count the amino acids that matter for charge
seqCount = {x: float(insulin.count(x)) for x in ['y','c','k','h','r','d','e']}

# pH loop
pH = 0
while (pH <= 14):
    netCharge = (
        # Positive charges: K, H, R
        +(sum({x: ((seqCount[x] * (10**pKR[x])) /
                  ((10**pH) + (10**pKR[x])))
               for x in ['k','h','r']}.values()))
        # Negative charges: Y, C, D, E
        -(sum({x: ((seqCount[x] * (10**pH)) /
                  ((10**pH) + (10**pKR[x])))
               for x in ['y','c','d','e']}.values()))
    )
    
    print('{0:.2f}'.format(pH), netCharge)
    pH += 1
