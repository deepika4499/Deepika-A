import jsonfilehandler

# Load JSON data
data = jsonfilehandler.readjsonfile('files/insulin.json')

if data != "":
    # Retrieve insulin sequences
    bInsulin = data['molecules']['bInsulin']
    aInsulin = data['molecules']['aInsulin']
    insulin = bInsulin + aInsulin

    molecularWeightInsulinActual = data['molecularWeightInsulinActual']

    print('bInsulin: ' + bInsulin)
    print('aInsulin: ' + aInsulin)
    print('molecularWeightInsulinActual: ' + str(molecularWeightInsulinActual))

    # Calculating molecular weight of insulin
    aaWeights = data['weights']

    # Count each amino acid in the insulin sequence
    aaCountInsulin = {x: float(insulin.upper().count(x)) for x in
                      ['A','C','D','E','F','G','H','I','K','L','M','N','P','Q','R','S','T','V','W','Y']}

    # Multiply counts × weights
    molecularWeightInsulin = sum(
        {x: (aaCountInsulin[x] * aaWeights[x]) for x in
         ['A','C','D','E','F','G','H','I','K','L','M','N','P','Q','R','S','T','V','W','Y']}.values()
    )

    print("The rough molecular weight of insulin: " + str(molecularWeightInsulin))
    print("Percent error: " +
          str(((molecularWeightInsulin - molecularWeightInsulinActual) / molecularWeightInsulinActual) * 100))

else:
    print("Error. Exiting program")